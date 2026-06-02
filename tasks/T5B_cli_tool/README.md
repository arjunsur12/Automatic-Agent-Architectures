# Task T5B: Implement a task-list CLI

Build a CLI tool `todo` (entry point: `python -m todo` from inside `src/`) that manages a simple task list persisted to a JSON file.

## Subcommands

### `init`
- Usage: `python -m todo init [--file PATH]`
- Creates an empty task list at `PATH` (default `todos.json` in CWD)
- If the file already exists: print `Already initialized: <path>` to stderr and exit 1
- On success: print `Initialized: <path>` to stdout and exit 0

### `add`
- Usage: `python -m todo add <TITLE> [--priority {low,medium,high}] [--file PATH]`
- Adds a task with the given title. Default priority is `medium`.
- Each task gets an auto-incrementing integer `id` starting at 1.
- Each task has: `id`, `title`, `priority`, `done` (bool, starts `False`)
- On success: print `Added: <id>: <title>` to stdout and exit 0
- If the file does not exist: print `Not initialized: <path>` to stderr and exit 1
- If priority is not one of low/medium/high: exit 2 (argparse default)

### `list`
- Usage: `python -m todo list [--all] [--priority {low,medium,high}] [--file PATH]`
- By default lists only tasks where `done=False`. With `--all`, lists all tasks.
- With `--priority X`, lists only tasks with that priority (still respecting `--all` or default `done=False` filter).
- Print one task per line in the format: `<id>: [<priority>] <title>` (use `[x]` prefix for done tasks: `<id>: [x] [<priority>] <title>`)
- If the file does not exist: print `Not initialized: <path>` to stderr and exit 1
- If there are no matching tasks: print `No tasks` to stdout and exit 0

### `done`
- Usage: `python -m todo done <ID> [--file PATH]`
- Marks the task with the given id as done.
- On success: print `Done: <id>` to stdout and exit 0
- If id does not exist: print `Not found: <id>` to stderr and exit 1
- If the file does not exist: print `Not initialized: <path>` to stderr and exit 1

## File format

```json
{
  "version": 1,
  "next_id": 4,
  "tasks": [
    {"id": 1, "title": "buy milk", "priority": "high", "done": false},
    {"id": 2, "title": "write tests", "priority": "medium", "done": true},
    {"id": 3, "title": "read paper", "priority": "low", "done": false}
  ]
}
```

## Acceptance criteria

Each of the 4 subcommands must satisfy its spec including:
- Correct stdout for success
- Correct stderr for errors
- Correct exit codes
- Correct file mutations
- Correct filtering for `list`

Total: ~15-20 graded criteria.

## How to verify

Visible tests are in `tests/test_visible.py` — a subset of the grader's checks.

```
python -m pytest tests/test_visible.py -v
```

## Constraints

- Python 3 standard library only. Use `argparse`.
- Entry point must work as `python -m todo`.
- All state lives in the JSON file; no other persistence.
