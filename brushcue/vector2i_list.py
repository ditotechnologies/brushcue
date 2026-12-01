# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 2eb917386430be45ec6738b46ee40e0d0b505962f684bdab77b7afac7e8a472b
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class Vector2iList(List):
    """List of Vector 2 Ints"""

    def __init__(self, inner, resolved_type=None):
        from .vector2i import Vector2i
        super().__init__(inner, Vector2i if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
