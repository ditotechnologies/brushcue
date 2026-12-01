# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 3296051f659f454f42e629ea5b46b0fee23b0f49bbf62bb0b8f4464adec3a86b
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class OkLabHistList(List):
    """List of OkLab Histograms"""

    def __init__(self, inner, resolved_type=None):
        from .ok_lab_hist import OkLabHist
        super().__init__(inner, OkLabHist if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
