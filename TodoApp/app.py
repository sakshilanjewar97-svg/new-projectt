from flask import Flask, render_template, request, redirect, url_for
from db import mysql, init_db

app = Flask(__name__)

init_db(app)

@app.route("/")
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM tasks")
    data = cur.fetchall()
    return render_template("index.html", tasks=data)


@app.route("/add", methods=["POST"])
def add_task():
    title = request.form["title"]

    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO tasks(title) VALUES(%s)", (title,))
    mysql.connection.commit()

    return redirect(url_for("index"))


@app.route("/delete/<int:id>")
def delete_task(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM tasks WHERE id=%s", (id,))
    mysql.connection.commit()

    return redirect(url_for("index"))


@app.route("/done/<int:id>")
def mark_done(id):
    cur = mysql.connection.cursor()
    cur.execute(
        "UPDATE tasks SET status='Done' WHERE id=%s", (id,)
    )
    mysql.connection.commit()

    return redirect(url_for("index"))

# Edit / Update Task
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_task(id):
    cur = mysql.connection.cursor()

    if request.method == "POST":
        title = request.form["title"]
        status = request.form["status"]

        cur.execute(
            "UPDATE tasks SET title=%s, status=%s WHERE id=%s",
            (title, status, id)
        )
        mysql.connection.commit()

        return redirect(url_for("index"))

    # GET request → fetch old data
    cur.execute("SELECT * FROM tasks WHERE id=%s", (id,))
    task = cur.fetchone()

    return render_template("edit_task.html", task=task)

@app.route("/")
def index1():
    status = request.args.get("status")

    cur = mysql.connection.cursor()

    if status:
        cur.execute("SELECT * FROM tasks WHERE status=%s", (status,))
    else:
        cur.execute("SELECT * FROM tasks")

    data = cur.fetchall()
    return render_template("index.html", tasks=data)

@app.route("/")
def index2():
    status = request.args.get("status")
    search = request.args.get("search")

    cur = mysql.connection.cursor()

    query = "SELECT * FROM tasks"
    params = []

    conditions = []

    if status:
        conditions.append("status=%s")
        params.append(status)

    if search:
        conditions.append("title LIKE %s")
        params.append(f"%{search}%")

    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    cur.execute(query, tuple(params))
    data = cur.fetchall()

    return render_template("index.html", tasks=data)



if __name__ == "__main__":
    app.run(debug=True)
