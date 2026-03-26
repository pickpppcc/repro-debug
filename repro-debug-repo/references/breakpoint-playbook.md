# Breakpoint playbook

Use only the section that matches the repo shape.

## Universal ordering

When you can only give 5–8 breakpoints, prefer this order:

1. Entrypoint
2. Config load
3. Routing / dispatch
4. Validation / auth / parsing
5. Core business logic
6. DB / external API / filesystem boundary
7. Response assembly / output formatting
8. Error handler / retry / cleanup

Prefer fewer breakpoints in execution order over many disconnected breakpoints.

## CLI / batch job repos

Good breakpoint targets:

- `main()` or command registration
- argument parsing
- config file/env loading
- top-level `run()` / `execute()` function
- the first loop over inputs/items
- the transformation/business-rule function
- write/save/publish boundary
- exception handling or summary output

## Web backend repos

Good breakpoint targets:

- server bootstrap (`main`, app factory, framework init)
- middleware that injects config/user/request context
- router/controller/handler for one chosen endpoint
- schema validation / auth check
- service layer function called by the handler
- repository/ORM/query or outbound API client
- serializer/presenter/response builder
- global error handler

## Frontend repos

Good breakpoint targets:

- app bootstrap (`main.tsx`, `index.tsx`, router init)
- route component for one target screen
- data-fetch hook/action/loader
- state update or reducer/store action
- transformation or selector that shapes server data
- submit handler / click handler for the main interaction
- API client method
- render branch that shows success/error state

## Library repos

Prefer a debug target that uses the library rather than a deep unit helper first.

Good breakpoint targets:

- documented example or focused test entrypoint
- public API function/class constructor
- normalization/validation step
- core algorithm or transformation
- adapter/integration boundary
- returned object/result shaping

## What to write in the final answer

For each breakpoint, give:

- order number
- file path and line if known; otherwise file + symbol and mark it inferred
- why to stop there
- what variable/state to inspect next
