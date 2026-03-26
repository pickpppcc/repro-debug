# repro-debug
A practical Codex skill for fast GitHub project reproduction: analyze the repo, configure the environment, run the project, generate VS Code debugging setup, and map a clear breakpoint tour through the core logic.


## What it does

This skill helps Codex:

- inspect an unfamiliar GitHub/local repository
- infer and set up the runtime environment
- follow README instructions and make the project run
- generate `.vscode/launch.json`
- suggest a breakpoint path for quickly understanding the code flow
- provide a concise debug walkthrough from entrypoint to core logic


## Install

Copy the `repro-debug-repo/` folder into:

`~/.codex/skills/`


## Example prompt

Use $repro-debug-repo to inspect this GitHub repository, set up the environment, run it, create VS Code launch.json, and suggest strategic breakpoints.
