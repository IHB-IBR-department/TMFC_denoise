import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
project = "TMFC_denoise"
copyright = "2026, Ruslan Masharipov"
author = "Ruslan Masharipov"
release = "v1.6.0"
root_doc = "index"
language = "en"
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]
extensions = ["sphinx.ext.autodoc", "sphinxcontrib.cairosvgconverter", "tmfc_docs"]

html_theme = "pydata_sphinx_theme"
html_title = "TMFC denoise"
html_static_path = ["_static"]
html_logo = "_static/logos/TMFC_denoise.svg"
html_favicon = html_logo
html_show_sourcelink = False
templates_path = ["_templates"]
html_css_files = ["common.css", "home.css", "panels.css", "pydata.css", "guide.css"]
html_theme_options = {
    "logo": {"text": html_title, "alt_text": html_title},
    "header_links_before_dropdown": 6,
    "navigation_depth": 2,
    "show_nav_level": 2,
    "secondary_sidebar_items": ["page-toc"],
    "navbar_persistent": ["search-button"],
}

# "section" keeps PyData's contextual menu. "full" lists all chapters.
navigation = os.environ.get("TMFC_NAV", "full")
if navigation == "full":
    html_sidebars = {"index": [], "**": ["tmfc-tree.html"]}
elif navigation == "section":
    html_sidebars = {page: [] for page in ("index", "workflow", "command_line_usage", "FAQ", "references")}
else:
    raise ValueError("TMFC_NAV must be section or full")

latex_engine = "pdflatex"
latex_use_xindy = False
latex_elements = {
    "papersize": "a4paper",
    "classoptions": ",openany,oneside",
    "fontpkg": r"\usepackage{lmodern}",
}
