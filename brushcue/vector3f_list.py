# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 095fbf524162cfd7ad380463a440642efdeff3c33142a79f547b133a14ce135b
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class Vector3fList(List):
    """List of Vector 3 Floats"""

    def __init__(self, inner, resolved_type=None):
        from .vector3f import Vector3f
        super().__init__(inner, Vector3f if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
