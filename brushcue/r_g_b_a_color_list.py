# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 14756ca684813143336dc7433f5e0857a2c9f22a1e019bec793a995a5e006033
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class RGBAColorList(List):
    """List of RGBA Colors"""

    def __init__(self, inner, resolved_type=None):
        from .r_g_b_a_color import RGBAColor
        super().__init__(inner, RGBAColor if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
