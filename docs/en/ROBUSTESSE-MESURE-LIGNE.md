# Observe the robustness of a line measurement

[Version française](../ROBUSTESSE-MESURE-LIGNE.md).

**Goal.** Distinguish a usable number, a completed calculation and an optimization status.
You will observe four small invented arrays. You will not search for a satellite.
The guide is for beginners aged 10 and up, with help preparing the tools.
It claims no child trial, verified school level or complete accessibility audit.

Plan `3d3acb3` and formula `54ef20c7da0a257a6fe26948b36c8298e954592c` precede the diagnostic.
The four cases stay fixed before their results. No setting is adapted to make them pass.

![Bilingual conceptual diagram: isolated historical function, four synthetic thumbnails, then observation of noise, finiteness, status and JSON](../images/schema-mesure-ligne.svg)

**Read without the image.** The historical function is isolated with its instructions intact.
Four drawings represent arrays `nominal`, `constant_zero`, `single_nan` and `controlled_unsuccessful`.
The first three observe real numerical calculation on synthetic data.
The last supplies a controlled optimizer reply without running Powell.
Results, warnings and limits are kept, without correcting the recipe.
These thumbnails are conceptual drawings, not array renders, real photographs or screenshots.

## 1. Understand the words

| Word | Meaning in this exercise |
|---|---|
| Array | A grid of numbers; here, it represents an invented image |
| Native pixel | One cell in this grid, before any reduction; coordinates start at zero |
| Noise | Small intensity variations; its estimate serves as a divisor here |
| Finite value | A number that is neither infinite nor `NaN`; this does not prove it is correct |
| `NaN` | A marker indicating that a numerical value is not a usable number |
| Optimization | A search for parameters to improve a numerical criterion |
| Status | Information about calculation termination, separate from the numbers returned |
| JSON serialization | Writing values into a data file readable by other tools |

The guided function `line_fit` receives an image and two starting points.
It estimates noise, normalizes intensities, then searches for a line near those points.
Its coordinates use native pixels. Its normalized signals are not calibrated photometric fluxes.
Its slope model does not represent every possible orientation.

In the historical source, noise divides values without a local guard against zero or a non-finite value.
The function also uses `fit.x` without consulting `fit.success`.
These findings motivate the exercise. They do not demonstrate a defect in real observations.

## 2. Prepare the tools

Open PowerShell at the root of the project copy containing the new diagnostic.
File [diagnose_line_measurement.py](../../examples/diagnose_line_measurement.py) must be present.
An already prepared `.venv` environment is required; see [installation](../../INSTALL.en.md).
A Python environment gathers the project's tools in a separate folder.

The record uses NumPy **2.4.1**, SciPy **1.18.1** and Astropy **7.2.0**.
The targeted recipe's dependencies are recorded in [satellite-tutorial.txt](../../requirements/satellite-tutorial.txt).
This batch does not repeat their download or an installation on a fresh computer.
The command below requests no FITS file, catalogue, orbit, real report, USB access or astronomical connection.

The application version remains `0.17.0-alpha.3`. This standalone diagnostic adds no `gar` command.
Older engines, thresholds, results and sources remain preserved.

## 3. Read the four fixed cases

Each array measures **128 × 128** cells.
Initial points are `[0,48]` and `[127,60.7]`, in x/y order.
Intensities are simulation numbers, without a calibrated photometric unit.

| Identifier | Fixed construction | What is observed |
|---|---|---|
| `nominal` | Normal noise with mean zero and standard deviation one, seed `2026120201`, plus a Gaussian line | Historical statistics and Powell, actually executed on the synthetic array |
| `constant_zero` | Zero array, same initial points | Actual behaviour, without imposing an error or return |
| `single_nan` | Nominal copy with pixel `[64,64]` replaced by `NaN` | Actual behaviour, without forcing the result category |
| `controlled_unsuccessful` | Exact nominal array; controlled optimizer reply | Finite `x=x0`, `success=False`, status `-99`; no Powell call |

The nominal line has amplitude **8** and Gaussian width **1.1 pixel**.
This width is its standard deviation. Its centre follows **y = 48 + 0.1x**.
Here is the preserved formula, to read without running it separately:

```python
rng=np.random.default_rng(2026120201)
yy,xx=np.indices((128,128))
rng.normal(0,1,(128,128))+8*np.exp(-0.5*((yy-(48+0.1*xx))/1.1)**2)
```

The last case is a **simulated state**.
Its fixed message is `controlled synthetic optimizer response; no Powell run`.
It shows how the function handles a supplied reply. It does not demonstrate an actual Powell failure.

## 4. Produce the diagnostic

Choose a new output. Copy the two lines, one at a time:

```powershell
.\.venv\Scripts\python.exe examples/diagnose_line_measurement.py --output local/mesure-ligne-01
$LASTEXITCODE
```

**Expected result of the steps.** Two files appear: `diagnostic.json` and `summary.csv`.
The last number is **0** when all four cases are recorded and files written.
That zero does not mean every optimizer succeeds, all values are finite or the method is scientifically valid.

The diagnostic checks the source hash and isolates only its `line_fit` function.
It compares instructions before executing them. It does not import the complete recipe.
Calls are observed without changing arguments or results, except the last case's explicitly controlled reply.
The source remains [imaging.py](../../examples/satellite_recipe/imaging.py), with this hash:
`81fac4e5588cbe8f518c64dce2a975f608129bd528c7b3cd8f091c01805109e9`.

## 5. Read observed results

Local record from **2 December 2026**, in the environment described above.
Noise values in the table are rounded; JSON keeps full values.
Any difference during a new trial must remain preserved and explained.

| Case | Estimated noise | `success` / `status` | Finite endpoints | All numerical fields of the measurement finite | Strict historical JSON possible |
|---|---:|---|---|---|---|
| `nominal` | ≈1.029 | `True` / `0` | Yes | Yes | Yes |
| `constant_zero` | 0 | `False` / `3` | Yes | No | No |
| `single_nan` | ≈1.018 | `False` / `3` | Yes | No | No |
| `controlled_unsuccessful` | ≈1.029 | Controlled `False` / `-99` | Yes | Yes | Yes |

All four function calls returned a result in this record.
Zero and `NaN` cases contain non-finite signals despite finite endpoints.
The first keeps a `RuntimeWarning`, the second an `AstropyUserWarning`.
Their actual Powell calls return message `NaN result encountered.`.
Positive estimated noise in case `single_nan` therefore does not guarantee that later calculation stays finite.

For the controlled case, `powell_call_count` is `0` and `controlled_simulation` is `True`.
Finite values and possible JSON do not turn its imposed status into real convergence.

First read the CSV, with one value per line:

```powershell
Import-Csv -LiteralPath '.\local\mesure-ligne-01\summary.csv' | Format-List case_id,optimizer_success,optimizer_status,native_endpoints_finite,all_numeric_finite,historical_json_success
```

`native_endpoints_finite` checks endpoints only.
`all_numeric_finite` covers all numerical fields of the historical measurement.
`historical_json_success` indicates whether that measurement can be written unchanged as strict JSON.
It does not describe the scientific validity of its numbers.

Then inspect JSON details:

```powershell
$report = Get-Content -LiteralPath '.\local\mesure-ligne-01\diagnostic.json' -Raw | ConvertFrom-Json
$report.case_count
$report.versions
$report.cases | Select-Object case_id,execution,result_finiteness,historical_serialization
```

**Expected result.** The case count is **4**; versions and four records are displayed.
JSON also keeps warnings, possible exceptions and optimizer details.

A non-finite value becomes `null` in the strict representation, with its path and type in `nonfinite_values`.
That `null` is neither zero nor a value made valid.
In both affected cases, 10 measurement fields are non-finite.
The full log counts 11 because it also includes the optimizer's `fun`.
`result_finiteness.nonfinite_paths` concerns the measurement; `nonfinite_values` concerns the whole record.
CSV field `nonfinite_value_count` counts that whole record, not pixels, points or observations.

## 6. Make four small checks

1. Endpoints are finite, but signals are not. Is that contradictory? **No: they are different fields.**
2. The controlled case displays `success=False`. Did Powell fail? **No: Powell was not called in this case.**
3. The program ends with code 0. Is every case validated? **No: the diagnostic recorded their behaviour.**
4. Does `null` mean zero? **No: inspect the non-finite value's path and type.**

## 7. Understand errors

| Situation | Useful action |
|---|---|
| Python or the file cannot be found | Check the current folder and presence of the diagnostic; finish preparing tools |
| `ModuleNotFoundError` | Check dependencies in the same `.venv` environment |
| Output already exists | Keep the trial and choose `local/mesure-ligne-02` |
| Output is outside `local/` or uses a link, junction or reparse point | Choose a new ordinary folder strictly below `local/` in this Git copy |
| Historical source changed | Keep rejection; find the exact code without replacing the expected hash |
| A case keeps a warning or exception | Read its record; do not delete that outcome to make calculation look successful |
| Code 2 | Read the global stop: source, path, writing or incorrect argument; correct the cause before a new trial |

An argument error can also give code 2 before diagnosis.
A global error is not a zero-satellite result.
Do not erase a partial folder to hide a stop.

## 8. Keep the exact scope

These four arrays do not belong to the manifest of the sixteen public FITS files.
These trials demonstrate neither a defect in those FITS files nor an effect on the three matches.
They qualify no clock and confirm no identity.
They do not rerun the function's callers or their other checks.
The diagnostic corrects neither noise division nor status handling in the historical recipe.
Any eventual correction would need a separate plan and tests.
A finite or serializable measurement proves neither convergence, accuracy nor scientific suitability.
Older sources and results stay intact; no new real data or access permission is added.

## 9. References and manual versions

SciPy presents Powell as a method for optimizing a numerical criterion from initial parameters (SciPy community, s. d.-a).
The result distinguishes parameters `x`, indicator `success`, `status` and termination `message` (SciPy community, s. d.-b).
Status codes depend on the optimizer; those in the table do not define every method.
This information does not replace checks of scientific correctness.

Pages consulted on **2 December 2026** display manual **1.18.0**; execution uses **1.18.1**.
The coordinator's record states that versioned 1.18.1 links were inaccessible during that consultation.
Do not assign the installed dependency's version to the displayed manual.
The [writing rules](REDACTION-ACCESSIBLE.md) explain educational references and their limits.

- SciPy community. (s. d.-a). *minimize(method=’Powell’)*. In *SciPy v1.18.0 Manual*. Retrieved 2 December 2026, from [official Powell documentation](https://docs.scipy.org/doc/scipy/reference/optimize.minimize-powell.html).
- SciPy community. (s. d.-b). *OptimizeResult*. In *SciPy v1.18.0 Manual*. Retrieved 2 December 2026, from [official result documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.OptimizeResult.html).
