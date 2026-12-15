# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 14ad96d69cdadf35ccef639fcf03d5c19fd90e2e4d1230fee564340959d3cc29
# generated from templates/py_type.jinja

from __future__ import annotations

from . import _py as _internal, input_parsers
from .list import List


class IntList(List):
    """List of Ints"""

    def __init__(self, inner, resolved_type=None):
        from .int import Int
        super().__init__(inner, Int if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context).as_int_list()

    @staticmethod
    def empty() -> IntList:
        """Int List Empty

        Creates an empty list of Int Lists.

        Returns:
            Graph: A graph node producing a IntList.
        """
        result = _internal.int_list_empty_internal()
        return IntList(result)
