# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 8a9ab343277c4ef8db0b5b83a1b5335dd98ec2405dc14097abbbb163c346ec2c
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class PainterList(List):
    """List of Painters"""

    def __init__(self, inner, resolved_type=None):
        from .painter import Painter
        super().__init__(inner, Painter if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
