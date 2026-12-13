# Reproduce the local demonstration

[Overview](../README.md) · [Architecture](architecture.md) · [Experiments](experiments.md)

You do not need a cluster or cloud account to review the recorded results. The following walkthrough is a proposed reproduction of the original fake-provider experiment using synthetic values. It has been checked for manifest structure, not run against a live cluster during this documentation update.

## Offline numerical verification

From the repository root with Python 3:

    python tools/reproduce_results.py --check

This is read-only. To regenerate derived files, omit --check.

## Optional disposable local lab

Requirements: a working container runtime, minikube, kubectl and Helm. Use an isolated test profile; never run the following against a shared or production context. Historical versions are recorded in [tool-versions.txt](../results/tool-versions.txt), and the cloud pilot used ESO chart 2.4.1. The commands below use Bash-style quoting.

Start a fresh local profile and verify the context:

~~~bash
minikube start -p vkr-docs-lab
kubectl --context vkr-docs-lab get nodes
kubectl --context vkr-docs-lab create namespace secrets-lab
~~~

Install ESO in this disposable context:

~~~bash
helm repo add external-secrets https://charts.external-secrets.io
helm repo update external-secrets
helm upgrade --install external-secrets external-secrets/external-secrets --version 2.4.1 --kube-context vkr-docs-lab --namespace external-secrets --create-namespace --set installCRDs=true --wait
~~~

The pinned chart version is taken from the recorded cloud Helm list; the fresh installation is not an independently verified compatibility claim. If installation fails, inspect the chart's requirements before proceeding.

Apply the synthetic [fake store](examples/fake-store.yaml) and original [consumer deployments](../manifests/demo-app.yaml):

~~~bash
kubectl --context vkr-docs-lab apply -f docs/examples/fake-store.yaml
kubectl --context vkr-docs-lab -n secrets-lab wait --for=condition=Ready externalsecret/app-secrets --timeout=120s
kubectl --context vkr-docs-lab apply -f manifests/demo-app.yaml
kubectl --context vkr-docs-lab -n secrets-lab rollout status deployment/demo-env --timeout=120s
kubectl --context vkr-docs-lab -n secrets-lab rollout status deployment/demo-file --timeout=120s
~~~

Check only status and synthetic-value fingerprints. Do not print real Secret data.

~~~bash
kubectl --context vkr-docs-lab -n secrets-lab get secretstore,externalsecret
kubectl --context vkr-docs-lab -n secrets-lab logs deployment/demo-env --tail=3
kubectl --context vkr-docs-lab -n secrets-lab logs deployment/demo-file --tail=3
~~~

Change the fake provider's selected version:

~~~bash
kubectl --context vkr-docs-lab -n secrets-lab patch externalsecret app-secrets --type=json -p '[{"op":"replace","path":"/spec/data/0/remoteRef/version","value":"v2"}]'
~~~

Observe ExternalSecret status and the target Secret resourceVersion until reconciliation completes. Recheck both logs. The file fingerprint should eventually change; ENV should retain the initial fingerprint. After file propagation and reread are confirmed, restart only the disposable ENV deployment:

~~~bash
kubectl --context vkr-docs-lab -n secrets-lab rollout restart deployment/demo-env
kubectl --context vkr-docs-lab -n secrets-lab rollout status deployment/demo-env --timeout=120s
kubectl --context vkr-docs-lab -n secrets-lab logs deployment/demo-env --tail=3
~~~

Expected short fingerprints for these synthetic values are documented in the thesis. Timing may differ from the original pilot. Never use a real password with these log-producing demo consumers. Remove only the disposable profile when no longer needed, after checking that no unrelated workload is present.

## Optional cloud reproduction (not needed for the portfolio)

The original [local Lockbox](../manifests/eso-yandex-lockbox.yaml) and [cloud Lockbox](../manifests/eso-yandex-cloud-lockbox.yaml) manifests contain a placeholder for the external secret ID. Do not deploy them verbatim.

Provision an isolated Yandex Cloud test account/project and cluster, a synthetic Lockbox secret, a dedicated ESO service account with lockbox.payloadViewer scoped to the test secret, and a Kubernetes Secret containing its authorized key. Substitute the external secret identifier locally, select the correct namespace and reference Secret name, and verify status before deploying the matching [local](../manifests/demo-app-lockbox.yaml) or [cloud](../manifests/demo-app-cloud-lockbox.yaml) demo consumers.

Real authorization files must remain outside Git. The operator's referenced authorized key is itself sensitive and needs a lifecycle. Cloud infrastructure may incur charges. Use the provider's official documentation for provisioning and cleanup; do not apply historical identifiers or execute failure injection outside an isolated test.

## Other comparison scenarios

The retained Vault chart, Sealed Secrets and SOPS example artifacts describe the original study. Some example files are sanitized illustrative records; they are not a complete automated installation package. Generate fresh test keys in an isolated lab and use matching official tool versions rather than reusing historical key material.

This repository preserves the measured outcomes. It does not provision infrastructure automatically or require a cloud deployment.
