# Experiment protocol

[Overview](../README.md) · [Architecture](architecture.md) · [Results](results.md)

## Experimental setup

The practical study first compared minimal local scenarios, then transferred the chosen ESO + Lockbox model to Yandex MKS. Historical local profiles: dev, stage, prod. The cloud test used one managed cluster, one ready node, one test namespace, one external secret, and two consumer deployments. No actual user passwords were required for the controlled demo.

Tool versions are recorded in [results/tool-versions.txt](../results/tool-versions.txt), including kubectl 1.36.0, minikube 1.38.1, Helm 4.1.4, SOPS 3.12.2 and kubeseal 0.36.6. The cloud Helm record identifies External Secrets chart 2.4.1. These are historical versions, not an assertion of current compatibility or latest releases.

## Functional scenarios

The following outcomes are transcribed from thesis table 13 and the practical records; these tests have not been rerun for this GitHub documentation update.

| # | Scenario | Expected observation | Recorded |
| ---: | --- | --- | --- |
| 1 | Create Lockbox secret | ESO can read the authorized value | Passed |
| 2 | Create SecretStore and ExternalSecret | Target Kubernetes Secret appears | Passed |
| 3 | Start ENV consumer | Initial value is available | Passed |
| 4 | Start file consumer | Initial file is available | Passed |
| 5 | Create a new external version | Kubernetes Secret is updated | Passed |
| 6 | Observe file consumer | New value after file projection/reread | Passed |
| 7 | Restart ENV consumer | New value visible after Pod restart | Passed |
| 8 | Restart ESO | Existing Secret retained; reconciliation resumes | Passed |
| 9 | Temporarily deny external access | Sync fails, last valid value retained | Passed |
| 10 | Check local environment isolation | Separate profile resources | Passed |

## Timing procedure

For the local and cloud Lockbox update series:

1. Configure the target ExternalSecret with a one-minute refresh interval.
2. Record the initial state, create a new test-secret version, and start timing at that operation.
3. Poll for the expected version in Kubernetes Secret; stop timing when it appears.
4. Record application observation separately from materialization.
5. Repeat ten times for each contour with the same logical configuration.
6. Verify restart and permission-recovery scenarios separately.

The latency includes external version creation, periodic ESO reconciliation and measurement polling. Consumer update also includes kubelet propagation and rereading. The measured Kubernetes Secret update is not the same metric as end-to-end application refresh.

Raw CSV series: [local](../timing/lockbox-update-repeats-ms.csv), [cloud](../timing/cloud-lockbox-update-repeats-ms.csv), [fake provider](../timing/eso-local-update-repeats.csv). Derived charts read only numeric duration and repeat columns. The original value labels are not copied into the new tables.

Use [deployment.md](deployment.md) for a safe local walkthrough. Do not rerun historical cloud failure injection or change IAM permissions in an existing cluster merely to view this portfolio.
