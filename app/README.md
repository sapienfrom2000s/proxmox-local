# App Services

Custom microservices that run on the Kubernetes cluster.

## Structure

```
app/
├── api/      Flask API. Saves the to-dos in Postgres, and a copy of the list in Redis
└── web/      Web page, served by nginx
```
