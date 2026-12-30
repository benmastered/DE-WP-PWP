# Sphinx-Konfiguration, Aufbau wie BES-BHKW-Bibloc
project = "Propan-Wärmepumpe PWP"
author = "diethelm engineering"
copyright = "2026, diethelm engineering"
language = "de"
extensions = ["myst_parser", "sphinx_rtd_theme"]
myst_heading_anchors = 4
myst_enable_extensions = ["strikethrough", "tasklist"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]
# Die erzeugten Anleitungen index.<PWP_ID>.md stehen nicht in einem Inhaltsverzeichnis.
suppress_warnings = ["toc.not_included"]
html_theme = "sphinx_rtd_theme"
html_logo = "_static/images/diethelm-engineering.png"
html_static_path = ["_static"]
html_css_files = ["custom.css"]
html_theme_options = {
    "style_nav_header_background": "white",
    "collapse_navigation": False,
    "navigation_depth": 4,
}
latex_logo = "_static/images/diethelm-engineering.png"
