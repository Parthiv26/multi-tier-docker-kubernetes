
import os
import psycopg2
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "taskdb"),
        user=os.getenv("DB_USER", "taskuser"),
        password=os.getenv("DB_PASSWORD", "taskpassword"),
        port=os.getenv("DB_PORT", "5432")
    )


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/ready", methods=["GET"])
def readiness():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT 1")
        cur.close()
        conn.close()

        return jsonify({"status": "ready"}), 200

    except Exception:
        app.logger.exception("Readiness check failed")
        return jsonify({"status": "not ready"}), 503

@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT id, title FROM tasks ORDER BY id")
        rows = cur.fetchall()
        cur.close()
        conn.close()

        tasks = [{"id": row[0], "title": row[1]} for row in rows]
        return jsonify(tasks), 200

    except Exception:
        app.logger.exception("Database error")
        return jsonify({"error": "Database unavailable"}), 500


@app.route("/api/tasks", methods=["POST"])
def add_task():
    data = request.get_json(silent=True) or {}
    title = data.get("title", "").strip()

    if not title:
        return jsonify({"error": "Task title is required"}), 400

    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO tasks (title) VALUES (%s) RETURNING id",
            (title,)
        )

        task_id = cur.fetchone()[0]
        conn.commit()
        cur.close()
        conn.close()

        return jsonify({"id": task_id, "title": title}), 201

    except Exception:
        app.logger.exception("Database error")
        return jsonify({"error": "Unable to save task"}), 500


@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute(
            "DELETE FROM tasks WHERE id = %s RETURNING id",
            (task_id,)
        )

        deleted = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()

        if deleted is None:
            return jsonify({"error": "Task not found"}), 404

        return jsonify({"message": "Task deleted successfully"}), 200

    except Exception:
        app.logger.exception("Database error")
        return jsonify({"error": "Unable to delete task"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
