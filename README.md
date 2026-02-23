# Audiophiles' Music Manager - AMM

## Web based client

[![Codacy Badge](https://app.codacy.com/project/badge/Grade/7dccd15d9b7e468ea76696ea5fe39d66)](https://app.codacy.com/gh/pegasusict/AMM_web/dashboard?utm_source=gh&utm_medium=referral&utm_content=&utm_campaign=Badge_grade)

__AMM__ is a music management system for very large collections.

Web interface base URL: `http://amm.pegasus-ict.nl/` (root path `/`).

It has the following processing capabilities:

* Importing / Parsing
* Fingerprinting
* Silence Trimming
* Converting
* Tag Retrieval
* Art Retrieval
* Lyrics Retrieval
* Tagging
* Renaming / Sorting
* exporting

## Modules

|Module     |Description                |Progress |
|-----------|---------------------------|--------:|
|Core       |Server                     |     90% |
|API Client |API client Interface       |    100% |
|Web        |Web Interface              |     10% |
|TUI        |CLI/Textual User Interface | planned |
|GUI        |Graphical Client           | planned |
|Mobile     |Mobile Client              | planned |

## user login via google oauth, admin approved registration

## Per-user playback

The system has a icecast like playbacksystem which works on a per-user basis.

## Planned capabilities

audiobook support?
crossfading

## Client Connectivity Helpers

## Single-Port Server Run

Use this for server deployment when AMM_web must be reachable on one port (default `127.0.0.1:3000`):

```bash
./scripts/run_single_port.sh
```

Optional overrides:

```bash
AMM_WEB_PORT=3000 ./scripts/run_single_port.sh
```

Note: host binding is fixed to `127.0.0.1` for reverse-proxy deployments.

Why this script: Reflex single-port production mode launches `granian`; the script prepends `.venv/bin` to `PATH` so startup is reliable.


- Offline/mock mode for AMM_web:
  - `export AMM_OFFLINE_MODE=1`
  - This lets login/dashboard/search run without a live server.
- GraphQL endpoint override:
  - `export AMM_GRAPHQL_URL=http://127.0.0.1:8000/graphql`

## Server Contract Checklist

Run the integration checks once AMM_core is running:

```bash
.venv/bin/python scripts/server_contract_check.py --url http://127.0.0.1:8000/graphql
```

Include auth-only checks (playlists/queue) with a token:

```bash
AMM_ACCESS_TOKEN="<jwt>" .venv/bin/python scripts/server_contract_check.py
```

## Smoke Tests

Run startup-critical smoke tests (route registration + page render/import checks):

```bash
.venv/bin/python -m unittest discover -s tests -p 'test_*.py'
```
