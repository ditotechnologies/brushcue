# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 1333ab2897e2b1bbdf69a0e600c5aa12398874076102a81e8f076469ff306b68
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class ColorProfileList(List):
    """List of Color Profiles"""

    def __init__(self, inner, resolved_type=None):
        from .color_profile import ColorProfile
        super().__init__(inner, ColorProfile if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
