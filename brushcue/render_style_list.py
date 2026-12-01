# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 8da65a124d10a95ce7e5b0f507869d888c212c8f720bc59928b5925d303fe2ec
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class RenderStyleList(List):
    """List of Render Styles"""

    def __init__(self, inner, resolved_type=None):
        from .render_style import RenderStyle
        super().__init__(inner, RenderStyle if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
