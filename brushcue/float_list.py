# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 7ada09427423935fd2c1aa1caa217c5e41eb3a21da4a8c8bf17d19b4931cb73e
# generated from templates/py_type.jinja

from __future__ import annotations

from . import _py as _internal, input_parsers
from .list import List


class FloatList(List):
    """List of Floats"""

    def __init__(self, inner, resolved_type=None):
        from .float import Float
        super().__init__(inner, Float if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context).as_float_list()

    @staticmethod
    def empty() -> FloatList:
        """Float List Empty

        Creates an empty list of Float Lists.

        Returns:
            Graph: A graph node producing a FloatList.
        """
        result = _internal.float_list_empty_internal()
        return FloatList(result)
