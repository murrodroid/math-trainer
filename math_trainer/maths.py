"""Render only inline authored mathematics. Drafts never use this path."""

import re
from html import escape
from xml.etree import ElementTree

from latex2mathml.converter import convert


def render_math(text: str) -> str:
    parts = text.split("$")
    if len(parts) % 2 == 0:
        raise ValueError("unclosed inline mathematics")
    for i, part in enumerate(parts):
        if i % 2 == 0:
            parts[i] = escape(part)
            continue
        if not part.strip() or part.count("{") != part.count("}"):
            raise ValueError("empty or unbalanced inline mathematics")
        try:
            math = convert(part)
            root = ElementTree.fromstring(math)
        except Exception as exc:
            # The converter raises unrelated exception types for malformed LaTeX.
            raise ValueError("invalid inline mathematics") from exc
        for node in root.iter():
            if (not node.tag.startswith("{http://www.w3.org/1998/Math/MathML}m")
                    or any(key.startswith("on") or key.endswith("href") or key == "style"
                           for key in node.attrib)
                    or re.search(r"\\[a-zA-Z]", node.text or "")):
                raise ValueError("unsupported inline mathematics")
        parts[i] = math
    return "".join(parts)
