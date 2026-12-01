# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 5b47be1def7e6b204a36d8a6fbda5f04a8efafd01243d8ae811b3758b0769ce2
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class OkLabColorList(List):
    """List of OkLab Colors"""

    def __init__(self, inner, resolved_type=None):
        from .ok_lab_color import OkLabColor
        super().__init__(inner, OkLabColor if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
