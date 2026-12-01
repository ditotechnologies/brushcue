# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 5d013f2d3f0d64f6d20922f2a6383aa722b39fdcd449e3afc74f79d050eda94d
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class BytesList(List):
    """List of Bytess"""

    def __init__(self, inner, resolved_type=None):
        from .bytes import Bytes
        super().__init__(inner, Bytes if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
