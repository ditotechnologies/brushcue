# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: c88421d2a12092d0f298c74d46c0f97e25f5bf26b43712a69e96b0a61c4ed015
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class XYZList(List):
    """List of XYZ Colors"""

    def __init__(self, inner, resolved_type=None):
        from .x_y_z import XYZ
        super().__init__(inner, XYZ if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
