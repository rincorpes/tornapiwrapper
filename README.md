<a href="https://github.com/cxdzc/TornAPIWrapper">
  <img src="https://github.com/cxdzc/TornAPIWrapper/assets/110936008/271aa9c8-280e-4fd9-be9e-cd8b88d53329" alt="Banner">
</a>

<div align="center">
<a href="https://pypi.org/project/TornAPIWrapper/"><img src=https://img.shields.io/pypi/v/tornapiwrapper?cacheSeconds=300></a>
<a href="https://pypi.org/project/TornAPIWrapper/"><img src=https://img.shields.io/pypi/pyversions/tornapiwrapper?cacheSeconds=300></a>
<a href="https://pypi.org/project/TornAPIWrapper/"><img src=https://img.shields.io/pepy/dt/tornapiwrapper?color=blue&cacheSeconds=300></a>
<a href="https://www.torn.com/api.html#:~:text=Patch%20Notes"><img src=https://img.shields.io/badge/patch-18.08.2026-c4c4c4?cacheSeconds=300></a>
<a rel="license" href="https://github.com/cxdzc/TornAPIWrapper/blob/main/LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-ab1436"/></a>
</div>

# 🌃 TornAPIWrapper
A Python wrapper for the [Torn City API v2](https://www.torn.com/swagger.php), providing access to [Torn City](https://www.torn.com) data.

### ✨ Features
* Sync and async support.
* Built-in API error handling.
* Modern, Pythonic API wrapper.


## 💾 Instructions
1. Install the [TornAPIWrapper](https://pypi.org/project/TornAPIWrapper) package with `pip install tornapiwrapper`.
2. Create a Torn [API key](https://www.torn.com/preferences.php#tab=api).
3. Check out the [examples](https://github.com/cxdzc/TornAPIWrapper/tree/main/Examples) and documentation to familiarize yourself with the API.
4. Start programming.

## 📑 Documentation

The documentation is split into authored guides plus an auto-generated API reference.

Authored guides:

- getting started
- synchronous and asynchronous client usage
- filters and parameter handling
- error handling
- generated API reference

Generated API reference:

- `docs/source/api/`
- generated automatically by `sphinx-apidoc`
- refreshed by `make api`, `make html`, or `make.bat html`

External Torn references:

- **[Official Torn API Docs v2](https://www.torn.com/swagger.php)**: best for endpoints, parameters, response schemas, and request discovery.
- **[Official Torn API Docs v1](https://www.torn.com/api.html)**: useful for API keys, access levels, limits, error codes, and ToS details not covered in v2.

### Build Locally

Install the docs dependencies:

```bash
pip install -e .[docs]
```

Build the docs on Unix-like shells:

```bash
cd docs
make html
```

Build the docs on Windows:

```powershell
cd docs
.\make.bat html
```

The generated HTML output is written to `docs/_build/html`.

# 💝 Contributors
<a href="https://github.com/cxdzc/TornAPIWrapper/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=cxdzc/TornAPIWrapper" />
</a>
<br><br>

View [CONTRIBUTING.md](https://github.com/cxdzc/TornAPIWrapper?tab=contributing-ov-file) to contribute.

# 📜 License
> [!NOTE]
> This is not legal advice.

The content and software in this repository are licensed under the [MIT License](https://github.com/cxdzc/TornAPIWrapper?tab=MIT-1-ov-file), a simple and permissive license that allows use, modification, and distribution as long as the license notice is preserved.
