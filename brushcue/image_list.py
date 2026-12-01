# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 829dc8624c3f38d8bc071df44d5caa27b0fd5c1b748be4917fb97efd8057905d
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class ImageList(List):
    """List of Images"""

    def __init__(self, inner, resolved_type=None):
        from .image import Image
        super().__init__(inner, Image if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
