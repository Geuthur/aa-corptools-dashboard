<div align="center">

# 🩺 AA Corptools Dashboard

**Dashboard widget for [Alliance Auth](https://gitlab.com/allianceauth/allianceauth) that shows members which of their characters are missing in Corptools.**
Members see right on the dashboard when a character is not registered or needs to be re-registered, so no one is forgotten.

[![Release](https://img.shields.io/pypi/v/aa-corptools-dashboard?label=release)](https://pypi.org/project/aa-corptools-dashboard/)
[![Python](https://img.shields.io/pypi/pyversions/aa-corptools-dashboard)](https://pypi.org/project/aa-corptools-dashboard/)
[![Django](https://img.shields.io/pypi/frameworkversions/django/aa-corptools-dashboard.svg?label=django)](https://pypi.org/project/aa-corptools-dashboard/)
[![License](https://img.shields.io/github/license/geuthur/aa-corptools-dashboard)](LICENSE)
<br>
[![Checks](https://github.com/Geuthur/aa-corptools-dashboard/actions/workflows/autotester.yml/badge.svg)](https://github.com/Geuthur/aa-corptools-dashboard/actions/workflows/autotester.yml)
[![codecov](https://codecov.io/gh/Geuthur/aa-corptools-dashboard/graph/badge.svg?token=B3BSovXASa)](https://codecov.io/gh/Geuthur/aa-corptools-dashboard)
[![pre-commit.ci status](https://results.pre-commit.ci/badge/github/Geuthur/aa-corptools-dashboard/master.svg)](https://results.pre-commit.ci/latest/github/Geuthur/aa-corptools-dashboard/master)
[![Translation status](https://weblate.geuthur.de/widget/allianceauth/aa-corptools-dashboard/svg-badge.svg)](https://weblate.geuthur.de/engage/allianceauth/)

[Features](#-features) · [Installation](#-installation) · [Permissions](#-permissions) · [Updating](#-updating) · [Translations](#-translations)

</div>

______________________________________________________________________

## ✨ Features

|     | Check              | What you get                                                                                                             |
| :-: | :----------------- | :----------------------------------------------------------------------------------------------------------------------- |
| ❌  | **Not registered** | Characters of the user that are not registered in Corptools are listed with name and portrait                            |
| ⚠️  | **Update issue**   | Registered characters that Corptools reports as inactive (issue with the last update) are listed with a re-register hint |
| ✅  | **All good**       | A confirmation is shown when every character is registered                                                               |
| 🔗  | **Direct link**    | A button leads to Corptools to register the missing characters                                                           |
| 🌍  | **Translations**   | Translated into several languages via Weblate                                                                            |

The widget is a regular Alliance Auth dashboard item. It uses the app name configured for Corptools (`CORPTOOLS_APP_NAME`, default "Character Audit") in its texts.

## 📦 Installation

> [!IMPORTANT]
> **Requirements:** Alliance Auth **5.2** or newer, Python 3.12 to 3.14 and [allianceauth-corptools](https://pypi.org/project/allianceauth-corptools/), which is installed automatically as a dependency.

### 1. Install the package

Activate the virtual environment of your Alliance Auth, then:

```shell
pip install aa-corptools-dashboard
```

### 2. Add the app to `local.py`

```python
INSTALLED_APPS += [
    "corptools",  # skip if already installed
    "ct_dashboard",
]
```

The app has no models, no scheduled tasks and no static files of its own, so there is nothing to migrate or collect.

### 3. Restart Alliance Auth

Restart your supervisor services (or containers) so the new app is loaded.

### 4. Give permissions

Give the members who should see the widget the Corptools permission `corptools.view_characteraudit` (see [Permissions](#-permissions)).

## 🔐 Permissions

AA Corptools Dashboard defines no permissions of its own. The widget is only shown to users who have this Corptools permission:

| Permission                      | Who should get it | Grants                                                        |
| :------------------------------ | :---------------- | :------------------------------------------------------------ |
| `corptools.view_characteraudit` | All members       | See the character check widget on the Alliance Auth dashboard |

> [!NOTE]
> The list of not registered characters is only shown once the user has at least one character registered in Corptools.

## 🔄 Updating

```shell
pip install -U aa-corptools-dashboard
```

Then restart Alliance Auth. Check the [CHANGELOG](CHANGELOG.md) for breaking changes first.

## 🌍 Translations

[![Translations](https://weblate.geuthur.de/widget/allianceauth/aa-corptools-dashboard/multi-auto.svg)](https://weblate.geuthur.de/engage/allianceauth/)

Help translate AA Corptools Dashboard into your language on [Weblate](https://weblate.geuthur.de/engage/allianceauth/).

## 🤝 Contributing

Bug reports and ideas are welcome in the [issues](https://github.com/Geuthur/aa-corptools-dashboard/issues). Before a pull request, please read the [contribution guidelines](CONTRIBUTING.md).

If you like the app, you can support it here:

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/W7W810Q5J4)
