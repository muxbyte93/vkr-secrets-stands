# Comparison and decision model

[Overview](../README.md) · [Architecture](architecture.md) · [Results](results.md)

## Scope

Four architectural approaches were evaluated for a pilot requiring an external source of truth, Kubernetes synchronization, multiple environments and moderate operational effort. Lockbox is the provider used with ESO; the fake provider is a separate local validation scenario, not an additional competing product.

| Approach | Main strength | Limitation for this pilot |
| --- | --- | --- |
| HashiCorp Vault | Full secret-management platform, policies, audit, dynamic credentials | Separate infrastructure and operating effort |
| Sealed Secrets | Encrypted manifests suitable for GitOps | The tested update flow requires resealing and applying a manifest |
| SOPS | File encryption for YAML/JSON and Git workflows | No standalone automatic synchronization to Kubernetes |
| ESO + Yandex Lockbox | Periodic synchronization from external versioned storage | Depends on provider access and synchronization; ESO is not a vault |

The assessment measures suitability for this scenario, not absolute security or overall product quality.

## Weights and scores

Source: thesis section 1.4, table 4 and appendix A. Score 1–3 indicates weak fit, 4–6 partial fit, 7–8 sufficient fit, 9–10 high fit. The weighted score is the sum of each score times its weight divided by 100. The original assessment used documentation, local validation and expert judgment.

| Criterion | Weight | Vault | Sealed Secrets | SOPS | ESO + Lockbox |
| --- | ---: | ---: | ---: | ---: | ---: |
| Security in target scenario | 22% | 10 | 5 | 4 | 9 |
| Multiple environments | 18% | 8 | 4 | 3 | 9 |
| Ease of use | 15% | 5 | 9 | 8 | 8 |
| Automatic update | 12% | 10 | 2 | 1 | 8 |
| Operational effort / cost | 10% | 4 | 10 | 10 | 8 |
| Scalability | 8% | 9 | 7 | 6 | 8 |
| Observability | 5% | 10 | 3 | 2 | 7 |
| Fit to target cloud | 10% | 7 | 6 | 6 | 10 |

![Recalculated weighted scores](assets/comparison.svg)

| Approach | Reported in thesis | Recalculated from matrix |
| --- | ---: | ---: |
| ESO + Lockbox | 8.6 | 8.55 |
| Vault | 7.9 | 7.91 |
| Sealed Secrets | 5.8 | 5.72 |
| SOPS | 5.1 | 4.92 |

The original document reports 5.8 for Sealed Secrets and 5.1 for SOPS; these differ from the literal weighted sums. The public summary retains both figures and does not silently revise the thesis. Both calculations preserve the same ordering and decision.

The thesis describes sensitivity checks with changes of ±2 percentage points and ±5 percentage points for key weights. These are reported results, not a newly reproduced sensitivity analysis here. Different priorities (for example an existing Vault deployment or a requirement for dynamic database credentials) may change the choice.

The transcribed [criteria matrix](criteria.csv) and [recalculation script](../tools/reproduce_results.py) allow readers to check the arithmetic offline.

## Local control scenarios

| Scenario | Recorded result |
| --- | --- |
| Vault dev configuration | Basic write/read succeeded; full production configuration was outside the measured operation |
| Sealed Secrets | Basic materialization and update succeeded through a repeated seal/apply cycle |
| SOPS | Encryption/decryption/apply succeeded; update required another manual cycle |
| ESO fake | SecretStore, ExternalSecret and local synchronization verified without external API |
| ESO + Lockbox | Automated synchronization from an external source verified |

The results do not imply that GitOps approaches cannot automate updates when combined with other tooling.
