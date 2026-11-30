# The Badge Is Red, the Logs Are Louder

A make.fun entry for **Midnight Red Build: Funniest Agent Excuse**.

The line:

> I read all 10,000 lines of logs at midnight and the build is still red — so I'm filing a bug against the badge.

Character count: 111 (within the 1–180 gate, single line, UTF-8).

## How to run

```sh
python3 main.py
```

This writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
after self-checking the gate (non-empty, at most 180 characters, single line,
valid UTF-8). Standard library only, deterministic, no network.
