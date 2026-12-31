
import argparse
import json
from pathlib import Path


def load_tasks(file):
    path = Path(file)
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_tasks(tasks, file):
    Path(file).write_text(
        json.dumps(tasks, indent=4),
        encoding="utf-8"
    )


def add_task(tasks, title, due=None):
    task = {
        "id": max((t["id"] for t in tasks), default=0) + 1,
        "title": title,
        "status": "pending",
        "due": due
    }
    tasks.append(task)
    return task


def filter_tasks(tasks, status=None, due_before=None):
    result = tasks

    if status:
        result = [t for t in result if t["status"] == status]

    if due_before:
        result = [
            t for t in result
            if t["due"] and t["due"] <= due_before
        ]

    return result


def complete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "done"
            return True
    return False


def delete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return True
    return False


def main():
    parser = argparse.ArgumentParser(
        description="Python Command-Line Task Manager"
    )
    parser.add_argument("--file", default="tasks.json")

    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add")
    add.add_argument("title")
    add.add_argument("--due")

    listing = sub.add_parser("list")
    listing.add_argument(
        "--status", choices=["pending", "done"]
    )
    listing.add_argument("--due-before")

    done = sub.add_parser("done")
    done.add_argument("id", type=int)

    delete = sub.add_parser("delete")
    delete.add_argument("id", type=int)

    args = parser.parse_args()
    tasks = load_tasks(args.file)

    if args.command == "add":
        task = add_task(tasks, args.title, args.due)
        save_tasks(tasks, args.file)
        print("Added:", task)

    elif args.command == "list":
        for task in filter_tasks(
            tasks, args.status, args.due_before
        ):
            print(task)

    elif args.command == "done":
        if complete_task(tasks, args.id):
            save_tasks(tasks, args.file)
            print("Task completed.")
        else:
            print("Task not found.")

    elif args.command == "delete":
        if delete_task(tasks, args.id):
            save_tasks(tasks, args.file)
            print("Task deleted.")
        else:
            print("Task not found.")


if __name__ == "__main__":
    main()
