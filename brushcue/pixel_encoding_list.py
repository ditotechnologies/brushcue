# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 5c19ff541cbf325ea40b6b0077cb5dbb2c1172710ee9786541d5f5ec5f0c5e87
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class PixelEncodingList(List):
    """List of Pixel Encodings"""

    def __init__(self, inner, resolved_type=None):
        from .pixel_encoding import PixelEncoding
        super().__init__(inner, PixelEncoding if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
