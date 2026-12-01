# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 2cef196dfdfe2ca9de7c55534d1d9e9b25a1a4bb5821d550bbb1a60c52584ef8
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class ColorRepresentationList(List):
    """List of Color Representations"""

    def __init__(self, inner, resolved_type=None):
        from .color_representation import ColorRepresentation
        super().__init__(inner, ColorRepresentation if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
