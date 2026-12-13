# Scope, limitations and next steps

[Overview](../README.md) · [Results](results.md) · [Deployment](deployment.md)

## Boundaries of the evidence

- The measured cloud scenario used one ready node, one namespace, one external secret and two demonstration consumers.
- Local dev/stage/prod were separate minikube profiles, not a validated multi-tenant production platform.
- Update series used ten repetitions each with refreshInterval = 1 minute; no load test, mass rotation, long-outage test or refresh-interval sweep was included.
- Measured latency includes polling and provider/network behavior. Kubernetes Secret update and application refresh are distinct events.
- Existing Secret retention during temporary access denial was observed for the tested lifecycle policies and configuration; it is not a general disaster-recovery or availability guarantee.
- The pilot used an authorized service-account key. A production design must secure and rotate that key, review RBAC and choose appropriate authentication.
- Short fingerprints were used for synthetic values only. Real low-entropy secrets must not be logged even in hashed form.
- Full corporate audit, centralized alerting, dynamic database credentials, encryption-at-rest policy validation, and production backup/restore were not established by this study.

## Recommendations derived from the work

Keep one external canonical source, define owners and rotation responsibilities, isolate accounts and secret references by environment, and verify the way applications consume new versions. Monitor store validity, ExternalSecret synchronization status and failures, time since last refresh and application readiness. Define recovery procedures and acceptable stale-value limits. ESO is a synchronization component, not a full secret lifecycle management system.

## Possible further work (not completed)

Evaluate multiple services and parallel rotation; measure shorter/longer refresh intervals and API load; implement infrastructure as code; extend scoped identities and observability; test failure modes and restore; design application reload strategies; formalize a threat model and incident response plan.

## Source and verification

This repository's research summary is based on the 2026 master's graduation project (chapters 1–3, conclusions and appendices A–D) and the existing experiment artifacts. The full academic manuscript and personal details are not part of this public package. The numerical summaries are reproducible offline. The cloud and Kubernetes experiments were not rerun during the documentation update.

The original study consulted the following official technical references (historical research context, not a claim of latest versions):

- [Kubernetes Secrets](https://kubernetes.io/docs/concepts/configuration/secret/)
- [Kubernetes Secrets good practices](https://kubernetes.io/docs/concepts/security/secrets-good-practices/)
- [External Secrets Operator — Yandex Lockbox provider](https://external-secrets.io/latest/provider/yandex-lockbox/)
- [Yandex Lockbox](https://yandex.cloud/ru/docs/lockbox/)
- [Yandex MKS / Lockbox tutorial](https://yandex.cloud/ru/docs/managed-kubernetes/tutorials/kubernetes-lockbox-secrets)
- [Vault](https://developer.hashicorp.com/vault/docs)
- [Sealed Secrets](https://github.com/bitnami-labs/sealed-secrets)
- [SOPS](https://github.com/getsops/sops)
- [Minikube](https://minikube.sigs.k8s.io/docs/)
