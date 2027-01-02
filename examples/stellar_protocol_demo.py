# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Écrire un protocole local neuf. EN: Write a new local protocol only."""
import argparse
import json
from pathlib import Path

from gar.stellar_protocol import build_protocol, validate_protocol
from gar.workset import no_links


def main():
    """FR : Refuser écrasement et chemins externes ; aucune image en entrée.
    EN: Reject overwrite and external paths; no image is accepted as input.
    The two JSON files describe and validate a future fictional experiment.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    output = args.output.absolute()
    if (output.exists() or '..' in output.parts
            or not output.is_relative_to(root / 'local') or not no_links(output)):
        parser.error('Sortie locale neuve requise. / New local output required.')
    protocol = build_protocol(root)
    report = validate_protocol(protocol, root)
    output.mkdir(parents=True)
    for name, value in [('protocol.json', protocol), ('validation.json', report)]:
        (output / name).write_text(json.dumps(value, indent=2, allow_nan=False) + '\n', encoding='utf-8')
    print('Protocole valide, expérience non exécutée. / Valid protocol, experiment not executed.')


if __name__ == '__main__':
    main()
