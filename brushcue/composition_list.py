# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: f7afb6d19763553277b6d9875c8c35e79825d5a714fab08b5274a7a84a46fe9f
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class CompositionList(List):
    """List of Compositions"""

    def __init__(self, inner, resolved_type=None):
        from .composition import Composition
        super().__init__(inner, Composition if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
