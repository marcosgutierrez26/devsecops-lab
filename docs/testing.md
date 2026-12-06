# Testing

Unit tests for the Flask API (`app/app.py`) with pytest.

## Setup

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r app/requirements.txt -r app/requirements-dev.txt

## Run

    pytest app/ -v

## Tests (`app/test_app.py`)

| Test | Checks |
|---|---|
| `test_home_returns_ok` | `/` returns 200 and `status: ok` |
| `test_disk_returns_expected_fields` | `/disk` returns `total_gb`, `used_gb`, `usage_percent` and `level` |
| `test_clasificar_levels` | `clasificar()` returns `normal`, `WARNING` and `CRITICAL`, including the exact limits 80 and 90 |

Flask's `test_client()` sends requests to the API without starting the server.

## Verification

Changing `uso >= 80` to `uso > 80` in `clasificar()` made `test_clasificar_levels` fail
(`assert 'normal' == 'WARNING'`). After reverting the change, all 3 tests pass and pytest exits with `0`.

## Static analysis (Bandit)

    bandit -r app/ -x "*/test_*.py"

### Findings
| ID | Severity | File | Decision |
|---|---|---|---|
| B104 | Medium | `app/app.py` | **Fixed**: binding to `0.0.0.0` made the API reachable from any network interface |
| B101 | Low | `app/test_app.py` | **False positive**: `assert` is how pytest checks results, and tests are not deployed. Tests are excluded with `-x` |

### Fix for B104
- `app.py` now reads the host from the `HOST` environment variable and defaults to `127.0.0.1` (local only).
- The Dockerfile sets `ENV HOST=0.0.0.0`, because inside a container the app must listen on all interfaces.
  Access from outside is still restricted with `docker run -p 127.0.0.1:5000:5000`.

### Verification
- Bandit: 0 issues, exit code `0`.
- pytest: 3 passed.
- Docker: `curl http://127.0.0.1:5000/` returns `"status": "ok"`.

## Dependency scanning (pip-audit)

    pip-audit -r app/requirements.txt

- Result: **No known vulnerabilities found** (exit code `0`)
- Test with old versions (`Flask==2.2.4`, `Jinja2==3.1.2`): **14 known vulnerabilities**, exit code `1`
  The fix versions (Flask 3.1.3, Jinja2 3.1.6) are the ones pinned in `app/requirements.txt

## Test coverage (pytest-cov)

    pytest app/ --cov=app --cov-report=term-missing --cov-fail-under=90

- Coverage of `app/app.py`: **95%**. The only line not covered is `app.run(...)`, which starts
  Flask's development server and is not used by the tests or by Docker (gunicorn).
- Test files are excluded from the measurement in `.coveragerc` (`omit = */test_*.py`).
- `--cov-fail-under=90` makes pytest fail if coverage drops below 90%.
  Tested with `--cov-fail-under=99`: the 3 tests passed, but pytest failed with exit code `1`.

## Security headers and error handling

Before the change, `curl -i` showed `Server: Werkzeug/3.1.9 Python/3.14.4`, no security headers,
and an HTML page for 404 errors.

`app.py` now adds these headers to every response (`@app.after_request`):

| Header | Value | Purpose |
|---|---|---|
| `X-Content-Type-Options` | `nosniff` | The browser does not guess the content type |
| `X-Frame-Options` | `DENY` | The API cannot be embedded in another page (clickjacking) |
| `Content-Security-Policy` | `default-src 'none'; frame-ancestors 'none'` | Nothing is loaded from the responses |
| `Referrer-Policy` | `no-referrer` | The previous page is not sent |
| `Cache-Control` | `no-store` | Responses are not cached |

Errors 404, 405 and 500 return JSON (`{"error": "..."}`) without internal details.

### Verification
- 3 new tests: security headers, 404 and 405 in JSON. 6 passed, coverage 94.6%, Bandit: 0 issues.
- In Docker (gunicorn), the `Server` header is just `gunicorn`, without versions.
