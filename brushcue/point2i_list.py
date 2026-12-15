# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 86270a146729cac9aa2a3cbb7ec32665afc2410c260d516247b0fc204590f742
# generated from templates/py_type.jinja

from __future__ import annotations

from . import _py as _internal, input_parsers
from .list import List


class Point2iList(List):
    """List of Point 2 Ints"""

    def __init__(self, inner, resolved_type=None):
        from .point2i import Point2i
        super().__init__(inner, Point2i if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)

    @staticmethod
    def empty() -> Point2iList:
        """Point 2 Int List Empty

        Creates an empty list of Point 2 Int Lists.

        Returns:
            Graph: A graph node producing a Point2iList.
        """
        result = _internal.point2i_list_empty_internal()
        return Point2iList(result)
