"""Command-line interface for the task tracker.

Usage:
    python -m task_tracker add "Write proposal"
    python -m task_tracker list
    python -m task_tracker list done
    python -m task_tracker start <id>
    python -m task_tracker complete <id>
    python -m task_tracker delete <id>
"""

import argparse
import sys

from .store import TaskStore

DEFAULT_FILE = "tasks.json"

STATUS_MARKS = {"todo": "[ ]", "in-progress": "[>]", "done": "[x]"}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="task-tracker", description="Track your tasks from the terminal.")
    parser.add_argument("--file", default=DEFAULT_FILE, help="Path to the data file (default: tasks.json)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Add a task")
    p_add.add_argument("title", help="Task title")

    p_list = sub.add_parser("list", help="List tasks")
    p_list.add_argument("status", nargs="?", choices=["todo", "in-progress", "done"],
                        help="Filter by status")

    for name, status in (("start", "in-progress"), ("complete", "done")):
        p = sub.add_parser(name, help=f"Mark a task as {status}")
        p.add_argument("id", help="Task id")

    p_del = sub.add_parser("delete", help="Delete a task")
    p_del.add_argument("id", help="Task id")
    return parser


def print_task(task, index: int):
    mark = STATUS_MARKS.get(task.status, "[?]")
    print(f"{index:>2}. {mark} {task.title}  ({task.id})  [{task.status}]")


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    store = TaskStore(args.file)

    if args.command == "add":
        task = store.add(args.title)
        print(f"Added task {task.id}: {task.title}")

    elif args.command == "list":
        tasks = store.list(args.status)
        if not tasks:
            print("No tasks found.")
            return 0
        for i, task in enumerate(tasks, 1):
            print_task(task, i)

    elif args.command in ("start", "complete"):
        status = "in-progress" if args.command == "start" else "done"
        task = store.set_status(args.id, status)
        if task is None:
            print(f"Task {args.id} not found.")
            return 1
        print(f"Task {task.id} marked {status}.")

    elif args.command == "delete":
        if store.remove(args.id):
            print(f"Deleted task {args.id}.")
        else:
            print(f"Task {args.id} not found.")
            return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
