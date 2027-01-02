from dataclasses import asdict
import json
from flask import Blueprint, request, jsonify, abort
from app.db import get_db
from app.redis import get_redis
from app.todo import Todo

api = Blueprint("api", __name__)

# Redis keeps a copy of the whole list. Each change deletes the copy.
LIST_KEY = "todos"
# Two requests at the same time can leave an old copy, so it lives only a short time.
LIST_SECONDS = 10


@api.route("/health")
def health():
    return {"status": "ok"}


@api.route("/todos", methods=["POST"])
def create_todo():
    data = request.get_json()
    if not data or not data.get("title"):
        abort(400, description="title is required")
    todo = asdict(Todo(title=data["title"]))
    with get_db() as db:
        db.execute(
            "INSERT INTO todos (id, title, done, created_at)"
            " VALUES (%(id)s, %(title)s, %(done)s, %(created_at)s)",
            todo,
        )
        get_redis().delete(LIST_KEY)
    return jsonify(todo), 201


@api.route("/todos", methods=["GET"])
def list_todos():
    cached = get_redis().get(LIST_KEY)
    if cached:
        return jsonify(json.loads(cached))
    with get_db() as db:
        todos = db.execute("SELECT * FROM todos ORDER BY priority DESC, created_at").fetchall()
    get_redis().set(LIST_KEY, json.dumps(todos), ex=LIST_SECONDS)
    return jsonify(todos)


@api.route("/todos/<id>", methods=["GET"])
def get_todo(id):
    with get_db() as db:
        todo = db.execute("SELECT * FROM todos WHERE id = %s", [id]).fetchone()
    if not todo:
        abort(404)
    return jsonify(todo)


@api.route("/todos/<id>", methods=["PUT"])
def update_todo(id):
    data = request.get_json()
    if not data or not data.get("title"):
        abort(400, description="title is required")
    with get_db() as db:
        todo = db.execute(
            "UPDATE todos SET title = %s, done = %s WHERE id = %s RETURNING *",
            [data["title"], data.get("done", False), id],
        ).fetchone()
        get_redis().delete(LIST_KEY)
    if not todo:
        abort(404)
    return jsonify(todo)


@api.route("/todos/<id>", methods=["DELETE"])
def delete_todo(id):
    with get_db() as db:
        deleted = db.execute("DELETE FROM todos WHERE id = %s", [id]).rowcount
        get_redis().delete(LIST_KEY)
    if not deleted:
        abort(404)
    return "", 204
