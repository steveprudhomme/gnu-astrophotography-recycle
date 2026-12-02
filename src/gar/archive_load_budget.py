# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Estimer le chargement des entrées, pas la mémoire totale du processus.

Aucun FITS ou pixel n'est lu. Le modèle réserve huit octets par pixel décodé,
une copie de la plus grande pose et une marge fixe. Recherche, bibliothèques,
pression du système et décompression restent hors de cette estimation.

EN: Pure preventive budget for decoded input arrays, not process-wide peak RAM.

No FITS, pixels, filesystem or network is read by this internal component.
Eight bytes/pixel covers the supported real decoded input types. The estimate
adds one largest transient copy and a fixed reserve; library/interpreter/search
workspace, operating-system pressure and compression are outside this model.
"""
# FR : Les budgets sont en octets ; un Mio/MiB vaut 1 048 576 octets.
# EN: Budgets use bytes; one MiB equals 1,048,576 bytes.
MIB = 1024 * 1024
DEFAULT_MAXIMUM_LOAD_BYTES = 256 * MIB
RESERVE_BYTES = 16 * MIB
DECODED_BYTES_PER_PIXEL = 8
POLICY = 'decoded-inputs-preflight-v1'
BITPIX_VALUES = (8, 16, 32, 64, -32, -64)
_DEFAULT_CAPABILITIES = dict(maximum_frames=8, maximum_native_pixels=20_000_000,
                             minimum_axis=1, require_even=False, require_common_shape=False)


def validate_budget(value):
    """FR : Valider un entier positif d'octets, sans accepter un booléen.

    EN: Validate a positive byte-count integer, explicitly excluding booleans.
    Policy errors raise rather than pretending an image was searched and empty.
    FR : Une erreur de politique n'est pas un résultat vide de recherche.
    """
    if type(value) is not int or value <= 0:
        raise ValueError('Budget de chargement entier positif, en octets, requis.')
    return value


def normalize_capabilities(capabilities=None):
    """FR : Copier les capacités déclarées sans relever les plafonds préparés.

    Le processeur natif fournit ses contraintes ; les valeurs génériques
    servent aussi aux processeurs fictifs. Les clés inconnues sont refusées.
    EN: Copy and validate the processor's declared geometry/capacity contract.
    Generic defaults also support synthetic callbacks. Unknown keys and values
    beyond the prepared hard limits raise instead of silently changing policy.
    """
    if capabilities is not None and not isinstance(capabilities, dict):
        raise ValueError('Capacités du processeur sous forme de dictionnaire requises.')
    supplied = capabilities or {}
    if set(supplied) - set(_DEFAULT_CAPABILITIES):
        raise ValueError('Capacité de processeur inconnue.')
    result = _DEFAULT_CAPABILITIES | supplied
    for key in ('maximum_frames', 'maximum_native_pixels', 'minimum_axis'):
        if type(result[key]) is not int or result[key] <= 0:
            raise ValueError('Capacité entière positive requise : '+key)
    if result['maximum_frames'] > 64 or result['maximum_native_pixels'] > 20_000_000:
        raise ValueError('Capacité supérieure au domaine de chargement préparé.')
    for key in ('require_even', 'require_common_shape'):
        if type(result[key]) is not bool:
            raise ValueError('Capacité booléenne requise : '+key)
    return result


def assess_window_load(descriptors, *, capabilities=None,
                       maximum_load_bytes=DEFAULT_MAXIMUM_LOAD_BYTES):
    """Return an auditable decision from small, already read header descriptors.

    Descriptors contain dimensions=[height,width], bitpix, and compressed=False.
    BSCALE/BZERO do not lower the conservative 8-byte decoded-pixel allowance.
    Invalid metadata refuses; invalid policy raises. Integer arithmetic cannot
    wrap for very large declared dimensions, and no image array is allocated.

    FR : Décrire chaque pose par hauteur, largeur, BITPIX et absence de compression.
    La mise à l'échelle ne réduit pas la réserve de huit octets par pixel.
    Une métadonnée invalide donne un refus ; une politique invalide lève une erreur.
    Aucun tableau n'est alloué. Les entiers Python évitent le débordement du produit.
    """
    caps = normalize_capabilities(capabilities)
    budget = validate_budget(maximum_load_bytes)
    if not isinstance(descriptors, (list, tuple)):
        raise ValueError('Liste de descripteurs de poses requise.')
    decision = dict(policy=POLICY, status='refused', reason='empty_window',
                    frame_count=len(descriptors), capabilities=caps, maximum_load_bytes=budget,
                    estimated_loading_bytes=None, decoded_bytes=None, transient_copy_bytes=None,
                    reserve_bytes=RESERVE_BYTES, scope='decoded_inputs_and_one_transient_copy',
                    process_peak_measured=False, memory_exhaustion_impossible=False)
    if not descriptors:
        return decision
    if len(descriptors) > caps['maximum_frames']:
        return decision | dict(reason='processor_frame_capacity')
    counts, shapes = [], []
    for position, descriptor in enumerate(descriptors):
        invalid = decision | dict(reason='invalid_descriptor', refused_frame_index=position)
        if not isinstance(descriptor, dict):
            return invalid
        shape = descriptor.get('dimensions')
        if (not isinstance(shape, (list, tuple)) or len(shape) != 2
                or any(type(n) is not int or n <= 0 for n in shape)):
            return invalid
        bitpix = descriptor.get('bitpix')
        if type(bitpix) is not int or bitpix not in BITPIX_VALUES:
            return invalid | dict(reason='unsupported_storage')
        if descriptor.get('compressed', False) is not False:
            return invalid | dict(reason='unsupported_compression')
        pixels = shape[0] * shape[1]
        if pixels > caps['maximum_native_pixels']:
            return invalid | dict(reason='frame_pixel_limit')
        if min(shape) < caps['minimum_axis'] or (caps['require_even'] and any(n % 2 for n in shape)):
            return invalid | dict(reason='processor_geometry')
        counts.append(pixels)
        shapes.append(tuple(shape))
    if caps['require_common_shape'] and len(set(shapes)) != 1:
        return decision | dict(reason='processor_common_shape')
    # FR : Garder toutes les entrées et une copie transitoire de la plus grande.
    # EN: Retain all inputs plus one largest-frame transient copy and reserve.
    decoded = sum(counts) * DECODED_BYTES_PER_PIXEL
    transient = max(counts) * DECODED_BYTES_PER_PIXEL
    estimated = decoded + transient + RESERVE_BYTES
    return decision | dict(status='accepted' if estimated <= budget else 'refused',
                           reason='within_loading_budget' if estimated <= budget else 'loading_budget_exceeded',
                           estimated_loading_bytes=estimated, decoded_bytes=decoded,
                           transient_copy_bytes=transient)
