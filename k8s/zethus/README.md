# Zethus

ArgoCD deploys these files. The page is at https://zethus.home.

The database is Postgres. Its data is on the disk of alpha, in `/var/lib/zethus-postgres`.
There is no backup.

## Secrets

The secrets are in Doppler, project `zethus`, config `prd`:

| Name | What it is |
|---|---|
| `LLM_BASE_URL` | LLM address, without `/chat/completions` |
| `LLM_MODEL` | Model name |
| `LLM_API_KEY` | LLM key |
| `POSTGRES_PASSWORD` | Used only when the database is created. A later change must also be made in Postgres |
| `ZETHUS_WEBHOOK_TOKEN` | Alertmanager must send it |

The Doppler operator copies them to the cluster. It needs a read-only service
token of this config. Create it once:

```bash
doppler configs tokens create cluster --project zethus --config prd --plain |
  ssh cp 'sudo kubectl --kubeconfig /etc/kubernetes/admin.conf -n zethus create secret generic doppler-token --from-file=serviceToken=/dev/stdin'
```

## Add a user

```bash
kubectl -n zethus exec -it deploy/zethus-backend -- python scripts/add_user.py <email>
```
