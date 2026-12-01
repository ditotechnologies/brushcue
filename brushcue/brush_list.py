# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: d590cb6a60f6cd68c28a3e2dbcf47917a0c00ebb079c9589ceb37ebbb02dc528
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class BrushList(List):
    """List of Brushs"""

    def __init__(self, inner, resolved_type=None):
        from .brush import Brush
        super().__init__(inner, Brush if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
