# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 7efdba78bb2c7de530d80836196225c28d624225a64646b2990fcc036e691f9e
# generated from templates/py_type.jinja

from __future__ import annotations

from . import _py as _internal, input_parsers
from .list import List


class StringList(List):
    """List of Strings"""

    def __init__(self, inner, resolved_type=None):
        from .string import String
        super().__init__(inner, String if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)

    @staticmethod
    def empty() -> StringList:
        """String List Empty

        Creates an empty list of String Lists.

        Returns:
            Graph: A graph node producing a StringList.
        """
        result = _internal.string_list_empty_internal()
        return StringList(result)
