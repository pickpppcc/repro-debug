# Repo intake checklist

Use this file only when you need stack/version/setup reminders.

## 1. High-signal files

Check these first:

- `README*`, `docs/`, `CONTRIBUTING*`, `DEVELOPMENT*`
- `.env.example`, `.env.sample`, `docker-compose*.yml`, `Dockerfile`
- `Makefile`, `justfile`, `Procfile`, `Taskfile.yml`
- `.python-version`, `.nvmrc`, `.node-version`, `.tool-versions`

## 2. Runtime and package-manager clues

### Python

Signals:

- `pyproject.toml`
- `poetry.lock`
- `uv.lock`
- `requirements.txt` / `requirements-dev.txt`
- `Pipfile`
- `tox.ini`

Preferred order:

1. Use `uv` when `uv.lock` exists.
2. Use Poetry when `poetry.lock` exists or `tool.poetry` is present.
3. Use pip with `.venv` for `requirements*.txt` repos.
4. Use `pytest` / documented examples to prove the setup.

### Node.js / TypeScript

Signals:

- `package.json`
- `pnpm-lock.yaml`, `yarn.lock`, `package-lock.json`, `bun.lockb`
- `.nvmrc`, `.node-version`
- `turbo.json`, `nx.json`, workspace configs

Preferred order:

1. Honor `packageManager` in `package.json`.
2. Otherwise follow the lockfile.
3. Use `corepack enable` for `pnpm` / `yarn` when appropriate.
4. Prefer documented scripts such as `dev`, `start`, `test`, `serve`.

### Go

Signals:

- `go.mod`, `go.sum`
- `cmd/*/main.go`
- `Makefile`

Typical proof path:

- `go test ./...`
- `go run ./cmd/<app>` or the README command

### Rust

Signals:

- `Cargo.toml`, `Cargo.lock`
- `src/main.rs`, `src/bin/*`

Typical proof path:

- `cargo test`
- `cargo run -- ...`

### Java / Kotlin

Signals:

- `pom.xml`, `.mvn/`, `build.gradle`, `gradlew`
- Spring Boot config under `src/main/resources`

Preferred order:

1. Use wrapper scripts (`./mvnw`, `./gradlew`) when present.
2. Prefer a documented profile.
3. Capture required JDK version explicitly.

## 3. Service dependencies

Before debugging, identify whether the repo needs:

- database
- cache
- broker/queue
- object storage
- third-party APIs
- background worker
- browser frontend + backend together

If a dependency is optional for a narrow happy path, skip it and document the reduced scope.

## 4. Entry-point heuristics

Look for these in order:

- README commands
- `package.json` scripts
- `Makefile` targets
- `cmd/*/main.go`, `src/main.rs`, `main.py`, `manage.py`, `app.py`, `server.py`
- framework conventions: FastAPI `uvicorn`, Flask app object, Django `manage.py`, Next.js/Vite scripts, Spring Boot `Application` class

## 5. Verification checklist

To say “it runs”, capture one of:

- successful CLI output
- passing focused test/example
- server listening + one successful request
- frontend dev server URL + page load confirmation
- generated file/artifact

## 6. Common failure handling

When setup fails:

1. Quote the exact failing command.
2. Keep the exact error text.
3. Separate doc bugs from environment bugs.
4. Try one reasonable fix at a time.
5. If external secrets/services block progress, stop and report the blocker cleanly.
