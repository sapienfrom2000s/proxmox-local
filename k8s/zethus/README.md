# Zethus

ArgoCD deploys these files. The page is at https://zethus.home.

The database is Postgres. Its data is on the disk of alpha, in `/var/lib/zethus-postgres`.
There is no backup.

## Secret

The pods do not start without this secret. Create it once, on cp:

```bash
read -rsp "LLM API key: " LLM_API_KEY
kubectl -n zethus create secret generic zethus \
  --from-literal=LLM_BASE_URL=<address, without /chat/completions> \
  --from-literal=LLM_MODEL=<model name> \
  --from-literal=LLM_API_KEY="$LLM_API_KEY" \
  --from-literal=POSTGRES_PASSWORD="$(openssl rand -hex 24)" \
  --from-literal=ZETHUS_WEBHOOK_TOKEN="$(openssl rand -hex 24)"
```

## Add a user

```bash
kubectl -n zethus exec -it deploy/zethus-backend -- python -m zethus.add_user <email>
```
