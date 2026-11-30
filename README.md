# Property Manager

[![PyPI](https://img.shields.io/pypi/v/okoli-property-manager)](https://pypi.org/project/okoli-property-manager/)
[![Python](https://img.shields.io/pypi/pyversions/okoli-property-manager)](https://pypi.org/project/okoli-property-manager/)

A command line tool for tracking rental properties, tenants and leases, stored in a local SQLite database.

## Why

| Problem | How this tool helps |
|---|---|
| Rent and lease details end up scattered across spreadsheets and notes | One database holds properties, tenants and leases together |
| A property can be let twice by mistake | The database allows only one active lease per property |
| Lease end dates get missed | `expiring-leases` lists leases ending soon |
| Deleting a record loses its history | `archive-property` hides a property but keeps its history |
| Most tools need a server or an account | It runs on your own computer with nothing to set up |
Badges are small status pictures. These two show the latest version and supported Python versions, read from PyPI. They will say "package not found" until we publish to the real PyPI. That's expected.
The "Why" table is the part your friend's README is built around: the problem the reader has, and what your tool does about it. Every row is something your code really does, so please don't add rows for features we haven't built.
Part 2: Install and quick start
markdown

## Install

    pip install okoli-property-manager

Requires Python 3.9 or newer.

## Quick start

    property-manager seed
    property-manager list-properties
    property-manager list-leases
    property-manager expiring-leases --days 400

`seed` fills the database with fake sample data (three properties, two tenants and one lease), so you can try every command straight away. Running it twice is safe, because it adds nothing the second time.

The four-space indent in front of each command makes it a code block that shows on separate lines. (You asked how to do that earlier.) Leave a blank line before and after each block.

Part 3: Commands, data, development
markdown

## Commands

| Area | Commands |
|---|---|
| Setup | `init`, `seed` |
| Properties | `add-property`, `list-properties`, `view-property`, `update-property`, `archive-property`, `search-properties` |
| Tenants | `add-tenant`, `view-tenant`, `update-tenant`, `search-tenants` |
| Leases | `create-lease`, `list-leases`, `terminate-lease`, `expiring-leases`, `tenant-leases` |

Run `property-manager <command> --help` to see the options for any command.

## Where the data lives

The database is a single file at `~/.property_manager/property_manager.db`. Delete it to start again from scratch. Rent is stored as whole pence to avoid rounding errors.

## Development

    git clone https://github.com/Henry-Okoli/property_manager_cli.git
    cd property_manager_cli
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -e . pytest
    pytest

The code is in three layers: `cli.py` reads the command, the rules files (`properties.py`, `tenants.py`, `leases.py`) apply the business rules, and `db.py` talks to SQLite. The 11 tests use a temporary database, so they never touch your real data.