# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 8a6b4d0f97dafc06e749cc1e6485be4cddcf5745c4ffde14c115bdc298cb68c3
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class CurveList(List):
    """List of Curves"""

    def __init__(self, inner, resolved_type=None):
        from .curve import Curve
        super().__init__(inner, Curve if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
