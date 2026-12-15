# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 7725a9aa392555f2107f2ebdf18a70ef7f40e4524c57faabf1e8861a52d72043
# generated from templates/py_type.jinja

from __future__ import annotations

from . import _py as _internal, input_parsers
from .list import List


class Point2fList(List):
    """List of Point 2 Floats"""

    def __init__(self, inner, resolved_type=None):
        from .point2f import Point2f
        super().__init__(inner, Point2f if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)

    @staticmethod
    def empty() -> Point2fList:
        """Point 2 Float List Empty

        Creates an empty list of Point 2 Float Lists.

        Returns:
            Graph: A graph node producing a Point2fList.
        """
        result = _internal.point2f_list_empty_internal()
        return Point2fList(result)
