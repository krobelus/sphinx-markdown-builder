"""
A Sphinx extension to add markdown generation support.
"""

from sphinx_markdown_builder.builder import MarkdownBuilder

__version__ = "0.6.8"
__docformat__ = "reStructuredText"


def setup(app) -> "sphinx.util.typing.ExtensionMetadata":
    app.add_builder(MarkdownBuilder)
    app.add_config_value("markdown_http_base", "", "html", str)
    app.add_config_value("markdown_uri_doc_suffix", ".md", "html", str)
    app.add_config_value("markdown_anchor_sections", False, "html", bool)
    app.add_config_value("markdown_anchor_signatures", False, "html", bool)
    app.add_config_value("markdown_docinfo", False, "html", bool)
    app.add_config_value("markdown_bullet", "*", "html", str)
    app.add_config_value("markdown_github_flavored", False, "html", bool)

    return {
        "version": __version__,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
