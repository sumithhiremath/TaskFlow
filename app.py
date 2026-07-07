from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from database import (
    get_tasks,
    add_task,
    delete_task,
    complete_task,
    get_task,
    update_task
)

# Create Flask application
app = Flask(__name__)

# Required for Flash Messages
app.secret_key = "taskflow_secret_key"


# ---------------- HOME PAGE ---------------- #

@app.route("/", methods=["GET", "POST"])
def home():

    # If user submits the form
    if request.method == "POST":

        task = request.form.get("task")

        # Add task only if textbox is not empty
        if task:

            add_task(task)

            flash("Task added successfully!", "success")

            return redirect(url_for("home"))

    # Read all tasks from database
    tasks = get_tasks()

    # Calculate total tasks
    total_tasks = len(tasks)

    # Calculate completed tasks
    completed_tasks = 0

    for task in tasks:

        if task[2] == 1:

            completed_tasks += 1

    # Calculate pending tasks
    pending_tasks = total_tasks - completed_tasks

    # Calculate progress percentage
    if total_tasks == 0:

        progress = 0

    else:

        progress = int((completed_tasks / total_tasks) * 100)

    # Send everything to HTML
    return render_template(
        "index.html",
        tasks=tasks,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks,
        progress=progress
    )


# ---------------- COMPLETE TASK ---------------- #

@app.route("/complete/<int:id>")
def complete(id):

    complete_task(id)

    flash("Task completed successfully!", "success")

    return redirect(url_for("home"))


# ---------------- DELETE TASK ---------------- #

@app.route("/delete/<int:id>")
def delete(id):

    delete_task(id)

    flash("Task deleted successfully!", "success")

    return redirect(url_for("home"))


# ---------------- EDIT TASK ---------------- #

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):

    # If Update button is clicked
    if request.method == "POST":

        title = request.form.get("title")

        if title:

            update_task(id, title)

            flash("Task updated successfully!", "success")

            return redirect(url_for("home"))

    # Load existing task into edit page
    task = get_task(id)

    return render_template(
        "edit.html",
        task=task
    )


# ---------------- START APPLICATION ---------------- #

if __name__ == "__main__":
    app.run(debug=True)