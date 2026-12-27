# Changelog

## [In Development] - Unreleased

<!--
> [!NOTE]
>

> [!TIP]
>

> [!IMPORTANT]
>

> [!WARNING]
>

> [!CAUTION]
>

Section Order:

### Added
### Fixed
### Changed
### Removed
-->

<!-- Your changes go here -->

## [0.2.1] - 2026-12-27

### Fixed

- Weblate project slug in `.make/config.ini` is `allianceauth` (was `alliance-auth`), so `Report-Msgid-Bugs-To` in the translation files points to the right Weblate page
- Log entries show the calling module (e.g. `ct_dashboard.tasks`) instead of `ct_dashboard.providers` for every message: `AppLogger` names each entry after the module it comes from

### Changed

- Ruff replaces flake8, isort, black, pyupgrade, yesqa, black-disable-checker, pygrep-hooks and the pre-commit hooks `check-ast`, `debug-statements` and `check-builtin-literals`; `.flake8` and `.isort.cfg` move to `.ruff.toml`; pylint runs on all CPU cores (`--jobs=0`)

## [0.2.0] - 2026-12-09

### Fixed

- Dashboard status icons no longer call `format_html()` without arguments (deprecated in Django 5.0, `TypeError` since Django 6.0); the tooltip text is passed as a placeholder and escaped
- `make coverage` exits with the status of the test run instead of 0 when tests fail

### Changed

- Requires Alliance Auth 5.5 or newer and Python 3.12 or newer (Python 3.10 and 3.11 dropped)
- README: new layout with feature table, step-by-step installation and an update guide
- `stylelint` 18 and `stylelint-config-standard` 41; the pre-commit hook passes its environment as `--config-basedir`
- Node 26 (LTS) in CI and pre-commit; dev dependencies updated, including `eslint` `^10.15.0` (fixes the `minimatch` Dependabot alert)
- Add the `AppLogger` (prefix `[Corptools Dashboard]`) to `ct_dashboard/providers.py`; modules import `logger` from there and the unused module logger in `views.py` is removed
- Add the fixed ESI package metadata `__esi_compatibility_date__` and `__operations__` (`GetStatus`) to `ct_dashboard/__init__.py`
- CI aligned with the aa-example template: checks run only on pull requests and pushes to `master`, tests on Python 3.12 to 3.14 and MySQL 9.7, `release.yml` builds the package and attaches it to the GitHub release, the PyPI build test workflow is removed
- pre-commit and `tox.ini` target Python 3.12
- Tests use the shared `AuthTestCase` and `NoSocketsTestCase`, `UserMainFactory` and `EveCharacterFactory`, and the helpers from `aa-evesde-factory`; tests no longer access the network
- Tests: new tox environment `allianceauth-development` (`make tox-tests-development`) and non-blocking CI job "AA Development" against Alliance Auth 6 / Django 6

### Removed

- Eight empty stub modules in `ct_dashboard/` (`admin`, `app_settings`, `decorators`, `errors`, `forms`, `models`, `tasks`, `urls`)
- Own test helpers duplicated by `aa-evesde-factory` (`add_character_to_user`, token helpers, `load_allianceauth`, `allianceauth.json`, `create_user_from_evecharacter`, `load_characteraudit`)

## [0.1.0] - 2026-09-10

- pin `allianceauth` dependency to `>=5.2`
- pin `python` dependency to `>=3.10,<3.15`
- Optimized Tests
- Enhance Makefile and configuration management
- Added pre-commit hooks management in pre-commit.mk with commands for installation, uninstallation, updates, and checks.
- Improved Redis command management in redis.mk with better echo messages.
- Updated tests.mk to enhance test running and coverage reporting.
- Modified .pre-commit-config.yaml to use regex for JSON file exclusion.
- Updated CHANGELOG.md to include a section for new changes.
- Enhanced CODE_OF_CONDUCT.md with a structured table of contents.
- Improved CONTRIBUTING.md with a structured table of contents.
- Refactored Makefile to include dynamic configuration loading from .ini files. thanks to (@ppfeufer)
- Added database management tasks in database.mk for backup, restore, list, and delete operations.
- Introduced npm.mk for managing npm dependencies and scripts.

## [0.0.2] - 2026-06-03

### Added

- Compatibility to Alliance Auth v5
- Python 3.13 Support

### Removed

- Compatibility to Alliance Auth v4

## [0.0.1] - 2026-03-26

### Added

- Initial public release

<!-- Links -->

[0.0.1]: https://github.com/Geuthur/aa-corptools-dashboard/compare/v0.0.1...v0.0.1 "v0.0.1"
[0.0.2]: https://github.com/Geuthur/aa-corptools-dashboard/compare/v0.0.1...v0.0.2 "v0.0.2"
[0.1.0]: https://github.com/Geuthur/aa-corptools-dashboard/compare/v0.0.2...v0.1.0 "v0.1.0"
[0.2.0]: https://github.com/Geuthur/aa-corptools-dashboard/compare/v0.1.0...v0.2.0 "v0.2.0"
[0.2.1]: https://github.com/Geuthur/aa-corptools-dashboard/compare/v0.2.0...v0.2.1 "v0.2.1"
[in development]: https://github.com/Geuthur/aa-corptools-dashboard/compare/v0.2.1...HEAD "In Development"
