# Experimental results

[Overview](../README.md) · [Protocol](experiments.md) · [Recomputed summary](generated-summary.md)

The numbers come from the thesis tables 6, 8, 9, 14 and 15 and the repository's retained measurements. This update recalculates the numerical series, not the original infrastructure experiments.

## Lockbox update latency

![Local and cloud update series](assets/update-latency.svg)

| Metric | Local minikube prod | Yandex MKS |
| --- | ---: | ---: |
| First materialization | 610 ms | 1,747 ms |
| Update mean (10 repeats) | 50.3549 s | 50.2600 s |
| Minimum | 7.163 s | 11.259 s |
| Maximum | 57.421 s | 58.670 s |
| ENV consumer restart | 1.534 s | 1.765 s |
| Recovery after ESO restart | 1.768 s | 24.517 s |
| Recovery after access restored | 85.591 s | 73.033 s |
| Successful updates (recorded) | 10/10 | 10/10 |
| Last valid value on access error (recorded) | Retained | Retained |

At one decimal place the update means reproduce the reported 50.4 s and 50.3 s. The first repeat is substantially faster in both series because it occurred near a synchronization cycle; subsequent measurements cluster around 52–59 seconds. This is consistent with the chosen periodic refresh interval, not proof of a fixed delay or a universal SLA.

The raw local and cloud recovery duration files are linked in the [generated summary](generated-summary.md). For the cloud access-error scenario the recorded result explicitly confirms that Kubernetes Secret kept the last valid value. No newly collected timings are claimed.

## Other recorded timings

| Operation | Measured duration |
| --- | ---: |
| Create all three minikube profiles (wall-clock) | 101.714 s |
| Individual profiles dev / stage / prod | 34.084 / 32.893 / 35.637 s |
| Install ESO per local profile (mean) | 9.936 s |
| Fake provider first materialization (mean) | 0.205 s |
| Fake provider update (mean of 10) | 0.072 s |
| Create MKS cluster and node group | 552.678 s |
| Install ESO on MKS | 42.917 s |
| Prepare cloud secret and access | 11.002 s |
| Create authorization reference Secret | 1.670 s |
| Deploy cloud demo consumers | 20.610 s |

These preparation and first-run numbers measure selected operations on a prepared environment. They are not end-to-end deployment cost or a fair ranking of total installation effort. For the Vault preparation step the thesis table 6 says 0.45 s while timing/vault-install-ms.txt contains 413 ms; retain that difference explicitly.

## Practical observations

- The file consumer observed the updated value after the projected volume changed and the application reread it. A subPath mount or read-once application is not equivalent.
- The environment-variable consumer kept its original value until restarted.
- On temporary denial of Lockbox read access, the already materialized Secret remained available in the tested configuration; new versions could not synchronize.
- After access was restored, the next successful reconciliation recovered the synchronization. Recovery was slower than ordinary update on the measured pilot.
- ESO automates delivery. It does not create dynamic database credentials or replace the provider's lifecycle controls.

## Traceability

The offline tool reads the actual timing CSV/text files, validates the repeat sequences and calculates numeric summaries and SVG charts. It also recomputes the weighted matrix transcribed from the thesis. Run from repository root:

    python tools/reproduce_results.py --check

The check does not require network access, Kubernetes, cloud credentials or a Python dependency installation. See [limitations](limitations.md) for interpretation boundaries.
