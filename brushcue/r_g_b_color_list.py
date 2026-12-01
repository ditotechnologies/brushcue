# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 834a2e798828f51bca7b13e31b41d4af236f0528dc211456eb52c46389adfc45
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class RGBColorList(List):
    """List of RGB Colors"""

    def __init__(self, inner, resolved_type=None):
        from .r_g_b_color import RGBColor
        super().__init__(inner, RGBColor if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
