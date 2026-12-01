# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: a70aed87ff3f6c9b6e7c4e78857240aae27660eb6c6a82f0c2637711319b0e96
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class Vector2fList(List):
    """List of Vector 2 Floats"""

    def __init__(self, inner, resolved_type=None):
        from .vector2f import Vector2f
        super().__init__(inner, Vector2f if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
