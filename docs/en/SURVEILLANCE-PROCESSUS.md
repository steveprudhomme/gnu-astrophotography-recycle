# Monitor the actual Python process without images

[Version française](../SURVEILLANCE-PROCESSUS.md).

**Goal.** Check which program uses memory and stop its group if a limit is exceeded.
This guide accompanies `0.17.0-alpha.60`, Python equivalent `0.17.0a60`.
**Status: correction and demonstration checked without images; new scientific trials remain suspended.**

The [REG-18-G plan](../../ROADMAP.en.md#reg-18-g--actual-process-monitoring-1-january-2027) was published before the correction.
The coordinator reread the private Google Drive guide; its content is not redistributed.
The [writing rules](REDACTION-ACCESSIBLE.md) apply to both languages.
The path targets beginners aged 10 and above with support; no child trial is claimed.

## 1. Understand the problem

A **process** is a program that is running.
Its **PID** is the number Windows gives it.
A **launcher** starts another program.
In this Windows environment, the Python launcher and calculation program have different PIDs.

The first REG-18 guard measured the launcher.
Its readings near 4 MiB therefore do not describe calculation memory.
The [REG-18 fictional results](ESSAI-STELLAIRE-FICTIF.md#6-read-the-outcome-and-its-limits) are retained with this limit.
The correction does not repair their earlier measurements.

![Conceptual diagram: suspended launcher, Windows group, actual-process identity, reading before the task and group termination](../images/surveillance-processus.svg)

**Read without the image.** The coordinator creates a Windows group before resuming the suspended launcher.
The actual Python program sends its PID through an exchange bound to this launch.
The guard checks that this program belongs to the group before allowing its task.
It then measures memory and makes a final check before process exit.
A limit or error stops the group, including any members still running.
This diagram explains the design; it shows no photo, screenshot or actual measurement.

## 2. Keep the same limits

A **Windows group**, called a *Job Object*, contains the monitored processes.
Closing it can stop its members.
**Resident memory** is physical memory mapped to the process.
**Free RAM** is working memory still available on the computer.
One **MiB** is 1,048,576 bytes; one **GiB** is 1,073,741,824 bytes.

| Production check | Retained value |
|---|---|
| Maximum duration | 600 seconds |
| Resident memory | Strictly below 4 GiB |
| Free RAM | Strictly above 1 GiB |
| Free disk space | Strictly above 3 GiB |
| Reading interval | 0.1 second |

These limits stay identical; trials do not lower them to trigger a stop.
Monitoring is **sampled**: it reads the state at regular intervals.
It does not guarantee an instantaneous hard allocation limit.
The final check retains one last reading before the actual process exits.

## 3. Prepare an image-free trial

**Prerequisites.** Use Windows and PowerShell at the repository root, with its Python environment installed.
The [installation guide](../../INSTALL.en.md) explains preparation.
This example is not a new public `gar` command.

The trial uses only a fictional 64 MiB allocation, waits and control messages.
An **allocation** reserves memory for the program.
The example touches reserved pages so that memory use can be observed.
It generates no image, FITS, stellar source, detection or registration.

1. Open the repository directory in PowerShell.
   Expected result: the `examples` and `src` directories are visible.
2. Check that the output directory does not exist.

```powershell
Test-Path local/reg18g-demo
```

   Expected result: `False` for a first run.
3. Run the image-free demonstration.

```powershell
.venv/Scripts/python.exe -B examples/process_guard_demo.py --output local/reg18g-demo
```

   Expected result: a local report, with passed checks or explained errors.
4. Open the report as text.

```powershell
Get-Content local/reg18g-demo/result.json
```

   Expected result: identities, available readings, stops and the state of each trial.

The [demonstration program](../../examples/process_guard_demo.py) retains executable cases.
The [monitoring component](../../src/gar/process_guard.py) contains process checks.
Choose another new directory for another documentation trial; do not delete earlier evidence.

## 4. Distinguish trials and readings

| Image-free case | Expected check | Scope |
|---|---|---|
| 64 MiB allocation | Actual PID identified and memory growth observed | Actual reading on a fictional task |
| Normal completion | Final check and completed exit | No task process remains |
| Program error | Error retained and group closed | No invented success |
| Simulated memory limit | Actual group termination | Simulated control value, not a 4 GiB allocation |
| Missing or doubtful identity | Task refused | No silent substitution of the launcher |

A simulation sends the check a value that reaches the retained limit.
It checks the decision and actual termination; it does not measure actual 4 GiB consumption.
Reports must clearly distinguish these two things.
The trials qualify no astronomical observation.

## 5. Solve a problem

| Symptom | Action | Check |
|---|---|---|
| Directory already exists | Choose another directory under `local` | Earlier evidence retained |
| Windows or reading unavailable | Retain the refusal | No invented memory result |
| Missing or inconsistent PID | Retain the explained stop | No task allowed under doubtful identity |
| Allocation not visible | Read measurements and check state | Trial marked incomplete, without changing a limit |
| Simulated-limit stop | Read the demonstration case | Expected stop, clearly separate from an actual reading |
| Stellar command blocked | Read the current mandate | No new scientific calculation authorized |

A monitoring error must interrupt the task and retain its reason.
Do not bypass refusal by removing the group or raising caps.

## 6. Read the outcome and next step

**Correction checked without images.** The coordinator’s demonstration gives `status: pass` and six true checks.
Its report uses schema `gar-process-guard-demo-1`.
The documentation agent read this report; it did not rerun the cases.

| Observed case | State | Retained evidence |
|---|---|---|
| 64 MiB allocation | `complete` | Actual process identified, memory growth observed, final check and empty group |
| Fictional error | `worker_error` | Return code `1`, error retained and empty group |
| Simulated limit | `stopped` | Reason `resident_limit`, simulated value distinguished and group stopped |

In the allocation case, launcher and program PIDs differ.
Measured memory rises from about 16.53 MiB to a peak of 82.11 MiB.
Observed growth is therefore about 65.58 MiB; these values describe this trial, not a universal minimum.
All three cases have a successful identity check and an empty group after closure.
Exact durations and peaks can vary on another computer.

| Report field | Observed value | Meaning |
|---|---|---|
| `checks.actual_worker_identified` | `true` | Actual process identified in all three cases |
| `checks.memory_growth_observed` | `true` | Fictional allocation visible in readings |
| `checks.limit_stops_job` | `true` | Simulated limit followed by actual termination |
| `checks.all_groups_empty` | `true` | No member left after closure |
| `original_memory_evidence_requalified` | `false` | Earlier REG-18 readings remain incomplete |
| `images_used` | `false` | No image used |
| `reserved_replayed` | `false` | No reserved replay |

The simulated limit retains the production value of 4,294,967,296 bytes.
The `simulated_readings` field is `true` in this case; the actual measured peak is retained separately.
No actual 4 GiB allocation is made to trigger this stop.
The demonstration has three cases; other refusals are checked in targeted tests.

The final reading occurs after the completion message and before process exit is permitted.
The `final_reading_after_completion` field is `true` for normal completion and the fictional error.
It stays `false` for the stopped limit case, which never reaches normal completion.
**16 targeted tests pass without images.** The [process tests](../../tests/test_process_guard.py) cover identity, measurement, refusal and cleanup.
The earlier 95 tests with fictional images were not rerun for this mandate.
The final code’s demonstration is retained at `local/reg18g-verified/result.json`.
The `local/reg18g-demo` output in the procedure is an example path; it must be new when used.
The scientific message remains `Nouvel essai scientifique non autorisé. / New scientific trial not authorized.`
Direct internal-worker invocation is also refused without a monitored context.

The correction does not repair earlier REG-18 memory evidence.
Scientific commands remain suspended; this delivery authorizes no new calculation or replay.
Engines, thresholds, caps, historical results and the reserved lock remain retained.
Process trials read or generated no image; no FITS, detector, registration, USB or catalogue was used.
This work establishes no star-count gain, natural recovery, discovery or independent scientific validation.
Beginner testing and overall accessibility compliance remain separate.

The [tutorial chapter 125](TUTORIEL.md#125-monitor-the-actual-process-without-images) repeats the short path.
A scientific decision must precede any further trial on scenes or Seestar copies.

## References

Microsoft. (n.d.). *GetProcessMemoryInfo function (psapi.h)*. Microsoft Learn. [Memory-statistics reading function](https://learn.microsoft.com/en-us/windows/win32/api/psapi/nf-psapi-getprocessmemoryinfo).

Microsoft. (n.d.). *Process memory usage information*. Microsoft Learn. [Resident memory and other statistics](https://learn.microsoft.com/en-us/windows/win32/psapi/process-memory-usage-information).

Python Software Foundation. (n.d.). *venv — Creation of virtual environments*. Python 3.13 documentation. [Virtual environments and Windows launchers](https://docs.python.org/3.13/library/venv.html).
