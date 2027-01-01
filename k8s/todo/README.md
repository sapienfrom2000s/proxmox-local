# Todo app

A web page, a Flask API, Postgres and Redis. Deployed to Kubernetes via ArgoCD.

## Architecture

```
  Browser ──▶ todo-web ──▶ todo-api ──▶ todo-postgres  (saves the to-dos)
              (nginx)      (Flask)  └─▶ redis          (copy of the list, 10 seconds)
```
