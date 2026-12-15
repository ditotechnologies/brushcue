# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 12f35d88cdb8436160ccccc73d4601af1360b0cd10db50ac8ea0dcf1b4b5bce6
# generated from templates/py_type.jinja

from __future__ import annotations

from . import _py as _internal, input_parsers
from .object import Object


class Null(Object):
    """An unconnected input"""

    def execute(self, context):
        return self._inner.execute(context)

    @staticmethod
    def null_value() -> Null:
        """Null Value

        Returns a null value

        Returns:
            Graph: A graph node producing a Null.
        """
        result = _internal.null_value_internal()
        return Null(result)
