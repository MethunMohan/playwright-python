# Playwright Python test framework

This repository contains a test automation framework for web user interfaces and APIs.
The framework uses Playwright with pytest.

Version 1 is a conventional framework. Later versions will add agentic testing. See "Roadmap".

## Tools and versions

| Tool | Version | Purpose |
|---|---|---|
| Python | 3.12 | Language |
| uv | 0.13 or later | Python version, virtual environment and packages |
| pytest-playwright | 0.10 or later | Browser automation and test runner (pytest) |
| Ruff | 0.17.7 | Linter and formatter (PEP 8) |
| pre-commit | 4.7 or later | Git hooks before each commit |
| gitleaks | 8.30.0 | Secret scan in each commit |

The `uv.lock` file holds the exact package versions.
The `.pre-commit-config.yaml` file holds the exact hook versions.

## Set up

1. Install uv. On macOS, use Homebrew: `brew install uv`.
2. Clone the repository.
3. Go to the repository folder.
4. Install the packages: `uv sync`.
5. Install the browser: `uv run playwright install chromium`.
6. Install the git hooks: `uv run pre-commit install`.

If your git configuration sets `core.hooksPath`, step 6 stops with an error.
In that case, run the hooks manually before each commit (see "Check the code").

## Run the tests

Run all tests:

```bash
uv run pytest
```

Run the tests with a visible browser:

```bash
uv run pytest --headed
```

## Check the code

Run all hooks on all files:

```bash
uv run pre-commit run --all-files
```

The hooks do these checks:

| Check | Tool |
|---|---|
| Remove spaces at the end of lines | pre-commit-hooks |
| Make sure that each file ends with one new line | pre-commit-hooks |
| Make sure that YAML and TOML files are valid | pre-commit-hooks |
| Stop large files | pre-commit-hooks |
| Find and fix code style errors | Ruff |
| Format the code | Ruff |
| Find secrets, for example tokens and passwords | gitleaks |
| Make sure that the commit message has the correct format | conventional-pre-commit |

If a hook changes a file, the commit stops.
Examine the change, add the file again, and do the commit again.

## Code style

The code follows PEP 8. Ruff checks and formats the code. Do not use other formatters, for example autopep8 or Black.

| Rule | Setting |
|---|---|
| Formatter | `ruff format` (compatible with Black) |
| Maximum line length | 88 characters (Ruff default) |
| Lint rules | `E`, `W` (PEP 8 style), `F` (errors), `I` (import order), `N` (names), `B` (possible bugs), `UP` (modern syntax), `PT` (pytest style) |
| Configuration | `[tool.ruff]` in `pyproject.toml` |

Do these steps before you commit:

1. Fix the code: `uv run ruff check . --fix`.
2. Format the code: `uv run ruff format .`.

Use these conventions:

- Add type hints to all functions in the framework code.
- Use `snake_case` for functions and variables. Use `PascalCase` for classes.
- Put assertions in tests, not in page objects.

Configure your editor to use Ruff. For VS Code, install the Ruff extension and set it as the default formatter.

## Commit messages

Use the Conventional Commits format: `type(scope): summary`.

- Write the summary in the imperative mood. Write "add", not "added".
- Use lower case. Do not put a full stop at the end.
- Use a maximum of 72 characters.

Use these two types for most work:

- `feat`: a new framework capability, for example a fixture, a page object or an API client.
- `test`: a new test case or a change to a test case.

Use the other types for other changes: `fix`, `refactor`, `perf`, `build`, `ci`, `docs`, `style`, `chore`, `revert`.

Use these scopes: `login`, `cart`, `checkout`, `api`, `fixtures`, `config`, `ci`.

Examples:

```text
feat(fixtures): add logged-in storage state
test(login): cover locked-out user
fix(cart): wait for badge with expect
```

## Design decisions

- **uv**: One tool controls the Python version, the virtual environment and the packages. The lock file gives the same versions on all computers and in CI.
- **Ruff**: One fast tool does the linting and the formatting. The style is checked by a tool, not in code review.
- **pre-commit**: The hooks give fast feedback before a commit. CI runs the same configuration, so nobody can skip the checks.
- **Chromium only**: The setup is fast. Firefox and WebKit can be added with one option.
- **All configuration in `pyproject.toml`**: One file holds the project, pytest and Ruff settings.

## Roadmap

**Version 1 (current):** UI and API tests, page objects, fixtures, data-driven tests, traces, parallel runs and CI.

**Version 2 (planned):** agentic testing. A human reviews all agent output.

- AI agents use the browser through the Playwright MCP server.
- Agents suggest new tests from user journeys. A human reviews each suggestion as a pull request.
- Agents suggest fixes for broken locators from the trace files.
- Evals measure the agent output. Example: does an agent-written test fail when the feature is broken?

**Why version 1 comes first:** agents work best on a clean framework. Clear page objects, small fixtures, tags and traces give agents good context.
