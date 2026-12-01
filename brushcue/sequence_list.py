# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 686002472036be1a66b72c39d45896472fdb38389abfbfe471cc634eb1e566d2
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class SequenceList(List):
    """List of Sequences"""

    def __init__(self, inner, resolved_type=None):
        from .sequence import Sequence
        super().__init__(inner, Sequence if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
