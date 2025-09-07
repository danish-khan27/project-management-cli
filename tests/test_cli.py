from main import build_parser

def run(argv):
    parser = build_parser()
    args = parser.parse_args(argv)
    assert hasattr(args, "func"), f"no handler for args: {argv}"
    args.func(args)

def test_add_user_and_list(capsys):
    run(["add-user", "--name", "Alex", "--email", "alex@example.com"])
    run(["list-users"])
    out = capsys.readouterr().out
    assert "Alex" in out

def test_full_flow(capsys):
    run(["add-user", "--name", "Alex"])
    run(["add-project", "--user", "Alex", "--title", "CLI Tool", "--due", "2025-10-01"])
    run(["add-task", "--project", "CLI Tool", "--title", "Implement add-task", "--assignee", "Alex"])
    run(["complete-task", "--project", "CLI Tool", "--title", "Implement add-task"])
    run(["list-tasks", "--project", "CLI Tool"])
    out = capsys.readouterr().out
    assert "Implement add-task" in out
    assert "done" in out
