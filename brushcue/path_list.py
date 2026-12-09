# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 37782f6c57b0f931f04393c22d5025ad0894b16bbf5ee40931a5d4c4d166f3d6
# generated from templates/py_type.jinja

from __future__ import annotations

from typing import TYPE_CHECKING

from . import _py as _internal, input_parsers
from .list import List

if TYPE_CHECKING:
    from . import path


class PathList(List):
    """List of Paths"""

    def __init__(self, inner, resolved_type=None):
        from .path import Path
        super().__init__(inner, Path if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)

    def combine(self) -> path.Path:
        """Path Combine

        Combines paths into one path with all their subpaths, in order. Overlaps aren't merged.

        Returns:
            Graph: A graph node producing a Path.
        """
        paths_parsed = input_parsers.parse_graph(self)
        result = _internal.path_combine_internal(paths_parsed)
        from .path import Path
        return Path(result)
