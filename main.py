import argparse
from typing import List
from rich import print
from rich.table import Table

from models import User, Project, Task
from utils.storage import load_all, save_all, find_user_by_name, find_project_by_title

def table_users(users: List[User]) -> Table:
    t = Table(title="Users")
    t.add_column("ID", justify="right")
    t.add_column("Name")
    t.add_column("Email")
    for u in users:
        t.add_row(str(u.id), u.name, u.email or "")
    return t

def table_projects(projects: List[Project], users: List[User]) -> Table:
    t = Table(title="Projects")
    t.add_column("ID", justify="right")
    t.add_column("Title")
    t.add_column("Owner")
    t.add_column("Due")
    t.add_column("Description")
    user_map = {u.id: u for u in users}
    for p in projects:
        owner = user_map.get(p.owner_id).name if user_map.get(p.owner_id) else f"#{p.owner_id}"
        t.add_row(str(p.id), p.title, owner, p.due_date or "", p.description or "")
    return t

def table_tasks(tasks: List[Task], users: List[User], project: Project) -> Table:
    t = Table(title=f"Tasks for '{project.title}'")
    t.add_column("ID", justify="right")
    t.add_column("Title")
    t.add_column("Status")
    t.add_column("Assignee")
    user_map = {u.id: u for u in users}
    for tk in [tt for tt in tasks if tt.project_id == project.id]:
        assignee = user_map.get(tk.assigned_to).name if tk.assigned_to and user_map.get(tk.assigned_to) else ""
        t.add_row(str(tk.id), tk.title, tk.status, assignee)
    return t

# -------- commands --------
def cmd_add_user(args):
    users, projects, tasks = load_all()
    if find_user_by_name(users, args.name):
        print(f"[red]User '{args.name}' already exists.[/red]")
        return
    user = User(args.name, email=args.email)
    users.append(user)
    save_all(users, projects, tasks)
    print(f"[green]Created user[/green] {user.name} (id={user.id}).")

def cmd_list_users(_args):
    users, _, _ = load_all()
    print(table_users(users))

def cmd_add_project(args):
    users, projects, tasks = load_all()
    owner = find_user_by_name(users, args.user)
    if not owner:
        print(f"[red]User '{args.user}' not found.[/red]")
        return
    proj = Project(args.title, owner_id=owner.id, description=args.description or "", due_date=args.due)
    projects.append(proj)
    save_all(users, projects, tasks)
    print(f"[green]Created project[/green] '{proj.title}' for {owner.name} (id={proj.id}).")

def cmd_list_projects(args):
    users, projects, _ = load_all()
    if args.user:
        owner = find_user_by_name(users, args.user)
        if not owner:
            print(f"[red]User '{args.user}' not found.[/red]")
            return
        projects = [p for p in projects if p.owner_id == owner.id]
    print(table_projects(projects, users))

def cmd_add_task(args):
    users, projects, tasks = load_all()
    project = find_project_by_title(projects, args.project)
    if not project:
        print("[red]Project not found or title is ambiguous.[/red]")
        return
    assignee = None
    if args.assignee:
        u = find_user_by_name(users, args.assignee)
        if not u:
            print(f"[red]Assignee '{args.assignee}' not found.[/red]")
            return
        assignee = u.id
    task = Task(args.title, project_id=project.id, assigned_to=assignee)
    tasks.append(task)
    save_all(users, projects, tasks)
    print(f"[green]Added task[/green] '{task.title}' to project '{project.title}' (id={task.id}).")

def cmd_list_tasks(args):
    users, projects, tasks = load_all()
    project = find_project_by_title(projects, args.project)
    if not project:
        print("[red]Project not found or title is ambiguous.[/red]")
        return
    print(table_tasks(tasks, users, project))

def cmd_complete_task(args):
    users, projects, tasks = load_all()
    project = find_project_by_title(projects, args.project)
    if not project:
        print("[red]Project not found or title is ambiguous.[/red]")
        return
    matches = [t for t in tasks if t.project_id == project.id and t.title.lower() == args.title.lower()]
    if not matches:
        print(f"[red]Task '{args.title}' not found in project '{project.title}'.[/red]")
        return
    task = matches[-1]
    task.status = "done"
    save_all(users, projects, tasks)
    print(f"[green]Completed task[/green] '{task.title}' in '{project.title}'.")

def build_parser():
    p = argparse.ArgumentParser(description="Project Management CLI")
    sub = p.add_subparsers(dest="command")

    u = sub.add_parser("add-user", help="Create a user")
    u.add_argument("--name", required=True)
    u.add_argument("--email", required=False)
    u.set_defaults(func=cmd_add_user)

    u = sub.add_parser("list-users", help="List users")
    u.set_defaults(func=cmd_list_users)

    pr = sub.add_parser("add-project", help="Create a project for a user")
    pr.add_argument("--user", required=True, help="Owner name")
    pr.add_argument("--title", required=True)
    pr.add_argument("--description", default="")
    pr.add_argument("--due", help="YYYY-MM-DD")
    pr.set_defaults(func=cmd_add_project)

    pr = sub.add_parser("list-projects", help="List projects (optionally by user)")
    pr.add_argument("--user")
    pr.set_defaults(func=cmd_list_projects)

    t = sub.add_parser("add-task", help="Add a task to a project")
    t.add_argument("--project", required=True)
    t.add_argument("--title", required=True)
    t.add_argument("--assignee")
    t.set_defaults(func=cmd_add_task)

    t = sub.add_parser("list-tasks", help="List tasks for a project")
    t.add_argument("--project", required=True)
    t.set_defaults(func=cmd_list_tasks)

    t = sub.add_parser("complete-task", help="Mark a task done")
    t.add_argument("--project", required=True)
    t.add_argument("--title", required=True)
    t.set_defaults(func=cmd_complete_task)

    return p

def main():
    parser = build_parser()
    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
