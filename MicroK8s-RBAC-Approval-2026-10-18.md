# MicroK8s RBAC activation — approved and verified

ServiceOps sandbox QA reproduced a cluster configuration gap: **both API servers use `--authorization-mode=AlwaysAllow`**. The declared controller roles therefore do not impose a permission boundary. No production Secret values were read to establish this; authorization reviews and the API-server arguments provided the evidence.

The owner explicitly approved this cluster-wide change on 2026-10-18. Both nodes now enforce `RBAC,Node`, all 32 configured workloads were checked, and sandbox creation was re-enabled on Helm 224. The shipped controller checks its own permissions before processing each batch and refuses an overprivileged or underprivileged account. CA/hostname verification remains enabled with the explicit legacy-CA compatibility option.

## Approved change and verification

1. Save the existing non-secret authorization configuration and RBAC definitions. Preserve administrator access and the existing data volumes.
2. Enable Node/RBAC authorization using the supported MicroK8s procedure, validating each control-plane endpoint. Change API authorization only; do not recreate the cluster or rotate credentials/data.
3. Verify API health, both nodes, DNS/CNI/ingress, registry, Cloudflare tunnels, code-server and all application workers. The inventory found 8 cluster bindings, 2 namespace bindings and 21 running pods. Four ordinary application pods mount unbound default accounts; do not grant them new permissions without a confirmed need.
4. Verify the sandbox account cannot read operations Secrets, create operations deployments or patch arbitrary PVs; verify it can manage its sandbox namespace and patch only its four pool PVs. Check both API servers, not only a load-balanced address.
5. Only after those checks, enable the ServiceOps controller through a backup/restore-verified Helm upgrade and repeat the complete isolated sandbox lifecycle. Verify public Access, readiness and all existing workloads again.

The initial live test already proved synthetic-only data, separate PostgreSQL/uploads, denied production-DB/Internet connections, DNS availability, resource deletion and clean database/upload reuse. The initial RBAC failure was corrected after approval; denied/allowed checks now pass at both endpoints. [Final evidence](docs/evidence/premium-20261018/rbac-acceptance.json). All temporary environments were removed. The fixed PV pool remains retained for approved future use.

References: [MicroK8s RBAC](https://canonical.com/microk8s/docs/multi-user), [MicroK8s launch configuration](https://canonical.com/microk8s/docs/add-launch-config), [Kubernetes authorization](https://kubernetes.io/docs/reference/access-authn-authz/authorization/).
