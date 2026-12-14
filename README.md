# Kubernetes Secrets Management

[![Portfolio CI](https://github.com/muxbyte93/vkr-secrets-stands/actions/workflows/portfolio-ci.yml/badge.svg?branch=main)](https://github.com/muxbyte93/vkr-secrets-stands/actions/workflows/portfolio-ci.yml)

Practical master’s thesis research, ITMO University (2026): local/cloud pilot and reproducible analysis of Kubernetes secret-management approaches.

**Stack:** Kubernetes · ESO · Lockbox · Helm · Python

[Portfolio](https://github.com/muxbyte93/muxbyte93) · [CI checks](https://github.com/muxbyte93/vkr-secrets-stands/actions/workflows/portfolio-ci.yml)

**Master's thesis research | ITMO University, 2026**

A comparative study and experimental pilot for managing application secrets in Kubernetes. The selected architecture uses External Secrets Operator (ESO) and Yandex Lockbox as an external source of truth.

[Русская версия](README.ru.md) · [Architecture](docs/architecture.md) · [Results](docs/results.md) · [Reproduce the lab](docs/deployment.md)

## Research question

How can a Kubernetes platform isolate secrets across environments, synchronize updates automatically and keep applications usable during a temporary external-access failure, without introducing unnecessary operational complexity?

## Contribution

- Compared four approaches: Vault, Sealed Secrets, SOPS and ESO + Lockbox using an eight-criterion weighted assessment.
- Built three isolated minikube profiles (dev, stage, prod), and a separate Yandex Managed Service for Kubernetes (MKS) pilot.
- Validated five local scenarios, including ESO's fake provider, and ten functional scenarios in the pilot.
- Measured the update of Kubernetes Secret separately from application consumption; compared file volumes with environment variables.
- Tested operator restart, access failure and recovery, and recorded the limits of the solution.

## Results at a glance

| Pilot metric | Local minikube + Lockbox | Yandex MKS + Lockbox |
| --- | ---: | ---: |
| First materialization | 0.610 s | 1.747 s |
| Mean update (10 runs each) | 50.4 s | 50.3 s |
| Recovery after ESO restart | 1.768 s | 24.517 s |
| Recovery after restoring access | 85.591 s | 73.033 s |
| Successful updates | 10/10 | 10/10 |

ESO refreshInterval was 1 minute. These measurements describe the recorded pilot, not a production SLA or load test.

![Twenty measured secret-update durations](docs/assets/update-latency.svg)

## Target architecture

~~~mermaid
flowchart LR
    L[Yandex Lockbox<br/>Versioned source of truth] --> E[External Secrets Operator]
    I[Scoped service account] -. auth .-> E
    E --> K[Kubernetes Secret]
    K --> F[Mounted file]
    K --> V[Environment variable]
    F --> A[Application rereads file]
    V --> R[Pod restart required]
~~~

ESO synchronizes the external value; it is not itself a secret vault. The application does not need to authenticate directly to Lockbox.

## Read the research

| Document | Scope |
| --- | --- |
| [Comparison](docs/comparison.md) | Weighted criteria, original assessment and transparent recalculation |
| [Architecture](docs/architecture.md) | Local/cloud contours, access boundaries, observability |
| [Experiments](docs/experiments.md) | Ten functional scenarios and measurement method |
| [Results](docs/results.md) | Recorded measurements, recovery behavior and interpretation |
| [Deployment](docs/deployment.md) | Safe local fake-provider walkthrough and optional cloud outline |
| [Limitations](docs/limitations.md) | Pilot boundaries and next steps |
| [Generated numerical summary](docs/generated-summary.md) | Recomputed from the raw timing files and thesis matrix |

## Repository map

- manifests/ — original lab manifests and illustrative configurations.
- results/ — historical experiment evidence.
- timing/ — raw duration measurements in milliseconds.
- vault-helm/ — retained Vault chart material.
- docs/ — research documentation, safe local example, charts and derived tables.
- tools/reproduce_results.py — offline recalculation; no Kubernetes or cloud access needed.

From the repository root, run:

    python tools/reproduce_results.py --check

This verifies the derived tables and charts. To regenerate them, omit --check. It does not rerun the Kubernetes experiments.

The thesis is a project of applied engineering research. This public summary is derived from its practical chapters and experimental records, not the full academic manuscript. Existing experiment files are retained. The demo uses synthetic values only; never put live credentials or real password fingerprints in this repository.

## Automated verification

CI recalculates the numerical summaries and charts without cloud credentials or cluster access. Historical experiments are not rerun.
