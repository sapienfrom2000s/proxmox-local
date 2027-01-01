# App Services

Custom microservices that run on the Kubernetes cluster.

## Structure

Each app has its own folder.

```
app/
└── todo/
    ├── api/      Flask API. Saves the to-dos in Postgres, and a copy of the list in Redis
    └── web/      Web page, served by nginx
```
