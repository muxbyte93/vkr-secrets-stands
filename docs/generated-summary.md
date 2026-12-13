# Generated numerical summary

Generated from repository timing files and the matrix transcribed from the thesis. Do not edit by hand.

## Update series

| Scenario | Repeats | Mean (s) | Min (s) | Max (s) | Median (s) |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Local Lockbox](../timing/lockbox-update-repeats-ms.csv) | 10 | 50.3549 | 7.1630 | 57.4210 | 54.8655 |
| [Cloud Lockbox](../timing/cloud-lockbox-update-repeats-ms.csv) | 10 | 50.2600 | 11.2590 | 58.6700 | 53.4545 |
| [ESO fake](../timing/eso-local-update-repeats.csv) | 10 | 0.0720 | 0.0700 | 0.0770 | 0.0710 |

| Repeat | Local (ms) | Cloud (ms) |
| ---: | ---: | ---: |
| 1 | 7163 | 11259 |
| 2 | 52355 | 53427 |
| 3 | 57363 | 53435 |
| 4 | 52393 | 53317 |
| 5 | 57396 | 58670 |
| 6 | 52387 | 53540 |
| 7 | 57340 | 53474 |
| 8 | 57421 | 58645 |
| 9 | 52424 | 53339 |
| 10 | 57307 | 53494 |

## Selected operation durations

| Operation | Local (ms) | Cloud (ms) |
| --- | ---: | ---: |
| First materialization | [610](../timing/eso-lockbox-first-working-secret-ms.txt) | [1747](../timing/cloud-eso-lockbox-first-working-secret-ms.txt) |
| ENV restart | [1534](../timing/demo-lockbox-env-restart-ms.txt) | [1765](../timing/demo-cloud-lockbox-env-restart-ms.txt) |
| ESO restart recovery | [1768](../timing/eso-restart-restore-ms.txt) | [24517](../timing/cloud-eso-restart-restore-ms.txt) |
| Access restored recovery | [85591](../timing/lockbox-access-restore-ms.txt) | [73033](../timing/cloud-lockbox-access-restore-ms.txt) |

## Weighted comparison

| Approach | Reported | Recalculated |
| --- | ---: | ---: |
| ESO + Lockbox | 8.6 | 8.55 |
| Vault | 7.9 | 7.91 |
| Sealed Secrets | 5.8 | 5.72 |
| SOPS | 5.1 | 4.92 |

Reported figures come from thesis table 7. The Sealed Secrets and SOPS differences are preserved and discussed in [comparison.md](comparison.md).
