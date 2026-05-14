# Python API Test Framework Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a maintainable Python REST API automation framework with configuration loading, HTTP client reuse, shared assertions, YAML test data, example tests, and documentation.

**Architecture:** The framework lives under `src/api_test_framework` and exposes focused modules for config, HTTP requests, assertions, logging, models, and YAML loading. Tests use `pytest` fixtures from `tests/conftest.py` to select environments and provide an `ApiClient`.

**Tech Stack:** Python 3.10+, pytest, httpx, pydantic, PyYAML, allure-pytest.

---

## File Map

- Create `pyproject.toml`: package metadata and dependencies.
- Create `pytest.ini`: pytest defaults and markers.
- Create `.gitignore`: Python, venv, cache, report, and secret exclusions.
- Create `README.md`: setup, run commands, structure, extension guide.
- Create `config/env.yaml`: sample multi-environment config.
- Create `config/headers.yaml`: shared headers and token placeholder.
- Create `data/users.yaml`: sample parameterized data.
- Create `src/api_test_framework/core/config.py`: validated settings loader and env var substitution.
- Create `src/api_test_framework/core/client.py`: synchronous HTTP client wrapper.
- Create `src/api_test_framework/core/assertions.py`: shared assertion helpers.
- Create `src/api_test_framework/core/logger.py`: safe framework logger.
- Create `src/api_test_framework/models/response.py`: response summary model.
- Create `src/api_test_framework/utils/yaml_loader.py`: YAML loader helper.
- Create `tests/conftest.py`: pytest CLI option and fixtures.
- Create `tests/test_config.py`: config behavior tests.
- Create `tests/test_assertions.py`: assertion behavior tests.
- Create `tests/test_client.py`: HTTP client behavior tests with `httpx.MockTransport`.
- Create `tests/test_users.py`: example REST API tests.
- Create `docs/project-structure.md`: directory conventions.
- Create `reports/.gitkeep`: keep reports directory.

## Task 1: Project Metadata And Structure

**Files:**
- Create: `pyproject.toml`
- Create: `pytest.ini`
- Create: `.gitignore`
- Create: package `__init__.py` files
- Create: `reports/.gitkeep`

- [ ] **Step 1: Write baseline files**

Create packaging, pytest, ignore, package marker, and report placeholder files.

- [ ] **Step 2: Verify Python can discover package**

Run: `python -m pytest --version`

Expected: pytest is available, or dependency installation is required.

## Task 2: YAML Loader And Config

**Files:**
- Test: `tests/test_config.py`
- Create: `src/api_test_framework/utils/yaml_loader.py`
- Create: `src/api_test_framework/core/config.py`
- Create: `config/env.yaml`
- Create: `config/headers.yaml`

- [ ] **Step 1: Write failing tests**

Test `load_yaml`, environment selection, missing env failure, and `${API_TOKEN}` substitution.

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_config.py -v`

Expected: FAIL because modules are not implemented.

- [ ] **Step 3: Implement minimal config and YAML loader**

Implement YAML parsing, Pydantic models, environment variable substitution, and clear exceptions.

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m pytest tests/test_config.py -v`

Expected: PASS.

## Task 3: Assertions

**Files:**
- Test: `tests/test_assertions.py`
- Create: `src/api_test_framework/core/assertions.py`

- [ ] **Step 1: Write failing tests**

Cover status code, response time, JSON parse, field existence, and field value checks.

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_assertions.py -v`

Expected: FAIL because assertion helpers are not implemented.

- [ ] **Step 3: Implement minimal assertions**

Implement focused helpers that raise `AssertionError` with actionable messages.

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m pytest tests/test_assertions.py -v`

Expected: PASS.

## Task 4: HTTP Client

**Files:**
- Test: `tests/test_client.py`
- Create: `src/api_test_framework/models/response.py`
- Create: `src/api_test_framework/core/logger.py`
- Create: `src/api_test_framework/core/client.py`

- [ ] **Step 1: Write failing tests**

Use `httpx.MockTransport` to verify base URL joining, default headers, request header override, method helpers, elapsed time capture, and response summary.

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_client.py -v`

Expected: FAIL because client modules are not implemented.

- [ ] **Step 3: Implement minimal client**

Implement `ApiClient`, `ApiResponse`, and logger setup without logging sensitive header values.

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m pytest tests/test_client.py -v`

Expected: PASS.

## Task 5: Pytest Fixtures And Example Tests

**Files:**
- Create: `tests/conftest.py`
- Create: `data/users.yaml`
- Create: `tests/test_users.py`

- [ ] **Step 1: Write example tests**

Add pytest CLI option `--env`, fixtures for `settings` and `api_client`, YAML-driven users test data, and example user API tests.

- [ ] **Step 2: Run focused example test**

Run: `python -m pytest tests/test_users.py -v`

Expected: PASS if network is available and the sample API is reachable; otherwise a clear connection failure.

## Task 6: Documentation And Full Verification

**Files:**
- Create: `README.md`
- Create: `docs/project-structure.md`

- [ ] **Step 1: Write docs**

Document installation, commands, directory rules, environment config, token handling, data-driven tests, reports, and extension points.

- [ ] **Step 2: Run full verification**

Run: `python -m pytest -v`

Expected: all local unit tests pass; network-dependent example tests may fail if the environment blocks external access.

## Self-Review

- Spec coverage: project structure, config, HTTP client, assertions, data-driven examples, reports, docs, and security boundaries are covered.
- Placeholder scan: no TODO/TBD placeholders are intentionally left.
- Type consistency: `ApiClient`, `ApiResponse`, `load_yaml`, `load_settings`, and assertion helper names are used consistently across tasks.
