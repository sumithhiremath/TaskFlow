import sqlite3


DATABASE = "taskflow.db"


def get_connection():

    conn = sqlite3.connect(DATABASE)

    return conn


def get_tasks():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks ORDER BY id DESC"
    )

    tasks = cursor.fetchall()

    conn.close()

    return tasks


def add_task(title):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks(title) VALUES(?)",
        (title,)
    )

    conn.commit()

    conn.close()


def delete_task(id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id=?",
        (id,)
    )

    conn.commit()

    conn.close()


def complete_task(id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET completed=1 WHERE id=?",
        (id,)
    )

    conn.commit()

    conn.close()


def get_task(id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE id=?",
        (id,)
    )

    task = cursor.fetchone()

    conn.close()

    return task


def update_task(id, title):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET title=? WHERE id=?",
        (title, id)
    )

    conn.commit()

    conn.close()