"""Build the Hyperclass guide against the current checkout."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import hyperclass  # noqa: E402

project = "Hyperclass"
author = "Grant Jenks"
copyright = "2026, Grant Jenks"
release = version = hyperclass.__version__
extensions = ["sphinx.ext.doctest"]
exclude_patterns = ["_build"]
html_baseurl = "https://grantjenks.com/docs/hyperclass/"
html_theme = "gjtheme"
html_theme_options = {"project_docs": True}
html_sidebars = {}
html_title = f"{project} {release}"
html_static_path = ["_static"]
html_css_files = ["guide.css"]
html_use_modindex = False
html_show_sourcelink = False
html_copy_source = False
highlight_language = "python"
