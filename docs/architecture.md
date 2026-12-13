# Target architecture

[Overview](../README.md) · [Comparison](comparison.md) · [Experiments](experiments.md)

The design follows the practical architecture of thesis chapter 2. Lockbox stores and versions the canonical value; ESO materializes it in Kubernetes. The application consumes a standard Kubernetes Secret rather than calling the provider's API.

## Local and cloud contours

~~~mermaid
flowchart TB
    subgraph Local[Local validation on one machine]
        D[Minikube dev]
        S[Minikube stage]
        P[Minikube prod]
        F[ESO fake provider]
        D --> F
        S --> F
        P --> F
        P --> PL[ESO + Lockbox]
    end
    subgraph Cloud[Yandex Cloud pilot]
        M[Managed Kubernetes cluster]
        N[One node group / one ready node]
        M --> N
        N --> CL[ESO + Lockbox in secrets-lab]
    end
    L[Yandex Lockbox] --> PL
    L --> CL
~~~

The three profiles were independent local clusters. The cloud pilot had one namespace, one test secret, one service account for ESO and two small consumer deployments. The cloud pilot was not a three-environment production deployment.

## Synchronization and application consumption

~~~mermaid
sequenceDiagram
    participant O as Secret owner
    participant L as Lockbox
    participant E as ESO
    participant K as Kubernetes Secret
    participant F as File consumer
    participant V as ENV consumer
    O->>L: Create new secret version
    E->>L: Periodic read (refreshInterval = 1m)
    L-->>E: Current value, authorized by scoped IAM
    E->>K: Materialize or update
    K-->>F: Project volume asynchronously
    Note over F: New value on reread, without subPath
    Note over V: Existing environment stays unchanged
    O->>V: Restart Pod when ready
    K-->>V: New environment at startup
~~~

The operator authenticates through a reference to a locally provisioned authorized service-account key. The repository's Lockbox examples use an identifier placeholder, not a live resource ID. Key issuance, storage and rotation remain separate responsibilities.

## Access boundaries

| Subject | Intended permission | Boundary |
| --- | --- | --- |
| Secret owner | Create/change the external value | External secret lifecycle |
| ESO cloud service account | lockbox.payloadViewer scoped to the required secret | No general folder-wide read in the pilot |
| ESO Kubernetes service account | Reconcile the target resources | Required namespace and operator RBAC |
| Application Pod | Read the explicitly mounted file or injected ENV | No application-wide Secret API get/list merely for mounting |
| Platform operator | Manage SecretStore and ExternalSecret | Reviewed configuration changes |

Separate accounts, stores and access policies for dev, stage and prod are a production recommendation, not a claim that the cloud pilot tested all three.

## Observability and failure handling

~~~mermaid
flowchart TD
    A[Sync fails] --> B{SecretStore valid?}
    B -->|No| C[Inspect provider authentication and store configuration]
    B -->|Yes| D[Inspect remote key, property and scoped permissions]
    C --> E[Check status and Kubernetes events]
    D --> E
    E --> F[Restore configuration or access]
    F --> G[Observe a new successful reconciliation]
    G --> H[Verify application reads the expected version]
~~~

Observe SecretStore and ExternalSecret conditions, last successful refresh, Kubernetes events, operator logs and Lockbox version history. The original demonstration used short fingerprints of synthetic values in application logs. Do not log real secrets or low-entropy password fingerprints.

A temporary access error preserved the previous materialized value in the tested configuration. It is not a universal guarantee under deletion, changed ownership/deletion policies or permanent provider failure.

[Deployment walkthrough](deployment.md) · [Limits](limitations.md)
