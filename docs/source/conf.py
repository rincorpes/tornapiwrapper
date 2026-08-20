"""
Sphinx configuration for the TornAPIWrapper documentation.
"""

from __future__ import annotations

import os
import re
import sys
from datetime import date
from pathlib import Path

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src"
PACKAGE_INIT = SRC / "TornAPIWrapper" / "__init__.py"

sys.path.insert(0, str(SRC))


# ---------------------------------------------------------------------------
# Project information
# ---------------------------------------------------------------------------

project = "TornAPIWrapper"
author = "cxdzc"
copyright = f"{date.today().year}, {author}"


def _docs_version() -> str:
    """
    Resolve the package version without importing the package.

    DOCS_VERSION can be supplied by CI/release workflows. Otherwise, the
    version is read directly from TornAPIWrapper.__version__.
    """
    if env_version := os.getenv("DOCS_VERSION"):
        return env_version

    init_source = PACKAGE_INIT.read_text(encoding="utf-8")
    match = re.search(
        r'^__version__\s*=\s*["\']([^"\']+)["\']',
        init_source,
        re.MULTILINE,
    )

    if match is None:
        raise RuntimeError(
            f"Could not resolve TornAPIWrapper version from {PACKAGE_INIT}"
        )

    return match.group(1)


release = _docs_version()
version = release


# ---------------------------------------------------------------------------
# Sphinx extensions
# ---------------------------------------------------------------------------

extensions = [
    "myst_parser",
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
    "sphinx_copybutton",
    "sphinx_design",
]


# ---------------------------------------------------------------------------
# Source configuration
# ---------------------------------------------------------------------------

templates_path = ["_templates"]

exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
]


# ---------------------------------------------------------------------------
# MyST
# ---------------------------------------------------------------------------

myst_enable_extensions = [
    "colon_fence",
    "deflist",
    "fieldlist",
]


# ---------------------------------------------------------------------------
# Autodoc / autosummary
# ---------------------------------------------------------------------------

autosummary_generate = True

autodoc_member_order = "bysource"
autodoc_preserve_defaults = True

# Keep type information in function and method signatures. For an API client,
# signatures are an important part of the generated reference documentation.
autodoc_typehints = "signature"


# ---------------------------------------------------------------------------
# Napoleon
# ---------------------------------------------------------------------------

napoleon_google_docstring = True
napoleon_numpy_docstring = False

napoleon_include_init_with_doc = False
napoleon_include_private_with_doc = False
napoleon_include_special_with_doc = False

napoleon_use_param = True
napoleon_use_rtype = True


# ---------------------------------------------------------------------------
# HTML output
# ---------------------------------------------------------------------------

html_theme = "furo"
html_title = project

REPO_URL = "https://github.com/cxdzc/TornAPIWrapper"
PYPI_URL = "https://pypi.org/project/TornAPIWrapper/"

html_theme_options = {
    "source_repository": f"{REPO_URL}/",
    "source_branch": "main",
    "source_directory": "docs/source/",
    "navigation_with_keys": True,
    "top_of_page_buttons": ["view", "edit"],
    "light_css_variables": {
        "color-brand-primary": "#0F766E",
        "color-brand-content": "#0B7285",
        "color-background-primary": "#FAFCFD",
        "color-background-secondary": "#EEF4F7",
        "color-code-background": "#F4F8FA",
    },
    "dark_css_variables": {
        "color-brand-primary": "#4FD1C5",
        "color-brand-content": "#7DD3FC",
        "color-background-primary": "#0F1720",
        "color-background-secondary": "#17202A",
        "color-code-background": "#111B24",
    },
    "footer_icons": [
        {
            "name": "GitHub",
            "url": REPO_URL,
            "html": """
                <svg
                    stroke="currentColor"
                    fill="currentColor"
                    stroke-width="0"
                    viewBox="0 0 16 16"
                    aria-hidden="true"
                >
                    <path
                        fill-rule="evenodd"
                        d="M8 0C3.58 0 0 3.58 0 8c0 3.54
                        2.29 6.53 5.47 7.59.4.07.55-.17
                        .55-.38 0-.19-.01-.82-.01-1.49
                        -2.01.37-2.53-.49-2.69-.94-.09-.23
                        -.48-.94-.82-1.13-.28-.15-.68-.52
                        -.01-.53.63-.01 1.08.58 1.23.82
                        .72 1.21 1.87.87 2.33.66.07-.52
                        .28-.87.51-1.07-1.78-.2-3.64-.89
                        -3.64-3.95 0-.87.31-1.59.82-2.15
                        -.08-.2-.36-1.02.08-2.12 0 0 .67-.21
                        2.2.82.64-.18 1.32-.27 2-.27.68 0
                        1.36.09 2 .27 1.53-1.04 2.2-.82
                        2.2-.82.44 1.1.16 1.92.08 2.12
                        .51.56.82 1.27.82 2.15 0 3.07-1.87
                        3.75-3.65 3.95.29.25.54.73.54 1.48
                        0 1.07-.01 1.93-.01 2.2 0 .21.15.46
                        .55.38A8.013 8.013 0 0 0 16 8c0-4.42
                        -3.58-8-8-8z"
                    />
                </svg>
            """,
            "class": "",
        },
        {
            "name": "PyPI",
            "url": PYPI_URL,
            "html": """
                <svg
                    stroke="currentColor"
                    fill="none"
                    stroke-width="1.5"
                    viewBox="0 0 24 24"
                    aria-hidden="true"
                >
                    <path d="M12 3 4 7v10l8 4 8-4V7l-8-4Z" />
                    <path d="m4 7 8 4 8-4" />
                    <path d="M12 11v10" />
                </svg>
            """,
            "class": "",
        },
    ],
}
