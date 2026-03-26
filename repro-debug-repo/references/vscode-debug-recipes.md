# VS Code debug recipes

Use only the section matching the repo's verified run path.

## Python: script or module

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Python: current app",
      "type": "debugpy",
      "request": "launch",
      "program": "${workspaceFolder}/path/to/main.py",
      "cwd": "${workspaceFolder}",
      "console": "integratedTerminal",
      "justMyCode": false
    },
    {
      "name": "Python: module",
      "type": "debugpy",
      "request": "launch",
      "module": "package.module",
      "cwd": "${workspaceFolder}",
      "console": "integratedTerminal",
      "justMyCode": false
    }
  ]
}
```

Notes:

- Prefer `module` when the README uses `python -m ...`.
- Add `args`, `env`, or `envFile` to match the verified command.
- For Django, usually debug `manage.py runserver` or the target management command.

## Python: pytest happy path

```json
{
  "name": "Pytest: focused case",
  "type": "debugpy",
  "request": "launch",
  "module": "pytest",
  "args": ["tests/path/test_file.py", "-k", "case_name", "-s"],
  "cwd": "${workspaceFolder}",
  "console": "integratedTerminal",
  "justMyCode": false
}
```

## Node.js / TypeScript: direct file

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Node: app",
      "type": "node",
      "request": "launch",
      "program": "${workspaceFolder}/path/to/index.js",
      "cwd": "${workspaceFolder}",
      "console": "integratedTerminal",
      "skipFiles": ["<node_internals>/**"]
    }
  ]
}
```

For TS entrypoints, replace `program` with the runtime the repo already uses, such as `tsx`, `ts-node`, or framework CLI.

## Node.js: npm/pnpm/yarn script

```json
{
  "name": "Node: dev script",
  "type": "node",
  "request": "launch",
  "runtimeExecutable": "npm",
  "runtimeArgs": ["run", "dev"],
  "cwd": "${workspaceFolder}",
  "console": "integratedTerminal",
  "skipFiles": ["<node_internals>/**"]
}
```

Adapt `runtimeExecutable` to `pnpm` or `yarn` when required.

## Frontend browser attach / launch

```json
{
  "name": "Chrome: frontend",
  "type": "pwa-chrome",
  "request": "launch",
  "url": "http://localhost:3000",
  "webRoot": "${workspaceFolder}"
}
```

Use this only after confirming the dev server URL.

## Go

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Go: launch app",
      "type": "go",
      "request": "launch",
      "mode": "auto",
      "program": "${workspaceFolder}/cmd/app",
      "cwd": "${workspaceFolder}"
    }
  ]
}
```

For tests, use `mode: "test"` and point `program` at the package directory.

## Rust

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Rust: current binary",
      "type": "lldb",
      "request": "launch",
      "cargo": {
        "args": ["build", "--bin", "app_name"]
      },
      "args": [],
      "cwd": "${workspaceFolder}"
    }
  ]
}
```

Use the real binary name from `Cargo.toml` or `src/bin/*`.

## Java / Spring Boot

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Java: launch app",
      "type": "java",
      "request": "launch",
      "mainClass": "com.example.Application",
      "projectName": "project-name",
      "cwd": "${workspaceFolder}"
    }
  ]
}
```

Prefer wrapper-driven runs for build/test commands, but use the actual application main class for launch.
