# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 88715db23d58d4d37040ec8d80331a3179288d0897418d0536122aa26f8680e6
# generated from templates/py_type.jinja

from __future__ import annotations

from typing import TYPE_CHECKING

from . import _py as _internal, input_parsers
from .object import Object

if TYPE_CHECKING:
    from . import bounds2f
    from . import painted_illustration_list
    from . import string


class Painter(Object):
    """Can draw in 2D. Using paths, brushes, fills and transforms to create your artwork."""

    def execute(self, context):
        return self._inner.execute(context)

    def add_ellipse_with_render_style(self, center, dimensions, rotation, render_style, instances) -> Painter:
        """Painter Add Ellipse with Render Style

        Adds an ellipse to the painter and draws it with the render style. Set some transforms on the ellipse as well.

        Args:
            center: Graph of Point2f
            dimensions: Graph of Vector2f
            rotation: Graph of Float
            render_style: Graph of RenderStyle
            instances: Graph of Transform2List

        Returns:
            Graph: A graph node producing a Painter.
        """
        painter_parsed = input_parsers.parse_graph(self)
        center_parsed = input_parsers.parse_graph(center)
        dimensions_parsed = input_parsers.parse_graph(dimensions)
        rotation_parsed = input_parsers.parse_float_graph(rotation)
        render_style_parsed = input_parsers.parse_graph(render_style)
        instances_parsed = input_parsers.parse_graph(instances)
        result = _internal.painter_add_ellipse_with_render_style_internal(painter_parsed, center_parsed, dimensions_parsed, rotation_parsed, render_style_parsed, instances_parsed)
        return Painter(result)

    def add_path_with_render_style(self, path, render_style, instances) -> Painter:
        """Painter Add Path with Render Style

        Adds a path to the painter and draws it with the render style. Set some transforms on the path as well.

        Args:
            path: Graph of Path
            render_style: Graph of RenderStyle
            instances: Graph of Transform2List

        Returns:
            Graph: A graph node producing a Painter.
        """
        painter_parsed = input_parsers.parse_graph(self)
        path_parsed = input_parsers.parse_graph(path)
        render_style_parsed = input_parsers.parse_graph(render_style)
        instances_parsed = input_parsers.parse_graph(instances)
        result = _internal.painter_add_path_with_render_style_internal(painter_parsed, path_parsed, render_style_parsed, instances_parsed)
        return Painter(result)

    def add_rectangle_with_render_style(self, center, dimensions, rotation, render_style, instances) -> Painter:
        """Painter Add Rectangle with Render Style

        Adds a rectangle to the painter and draws it with the render style. Set some transforms on the rectangle as well.

        Args:
            center: Graph of Point2f
            dimensions: Graph of Vector2f
            rotation: Graph of Float
            render_style: Graph of RenderStyle
            instances: Graph of Transform2List

        Returns:
            Graph: A graph node producing a Painter.
        """
        painter_parsed = input_parsers.parse_graph(self)
        center_parsed = input_parsers.parse_graph(center)
        dimensions_parsed = input_parsers.parse_graph(dimensions)
        rotation_parsed = input_parsers.parse_float_graph(rotation)
        render_style_parsed = input_parsers.parse_graph(render_style)
        instances_parsed = input_parsers.parse_graph(instances)
        result = _internal.painter_add_rectangle_with_render_style_internal(painter_parsed, center_parsed, dimensions_parsed, rotation_parsed, render_style_parsed, instances_parsed)
        return Painter(result)

    def add_styled_text(self, styled_string) -> Painter:
        """Painter Add Styled Text

        Adds a styled string to the painter, drawn on top of what the painter already contains.

        Args:
            styled_string: Graph of StyledString

        Returns:
            Graph: A graph node producing a Painter.
        """
        painter_parsed = input_parsers.parse_graph(self)
        styled_string_parsed = input_parsers.parse_graph(styled_string)
        result = _internal.painter_add_styled_text_internal(painter_parsed, styled_string_parsed)
        return Painter(result)

    def bounds(self) -> bounds2f.Bounds2f:
        """Painter Bounds

        Gets the bounding box of everything the painter draws, including brush radius.

        Returns:
            Graph: A graph node producing a Bounds2f.
        """
        painter_parsed = input_parsers.parse_graph(self)
        result = _internal.painter_bounds_internal(painter_parsed)
        from .bounds2f import Bounds2f
        return Bounds2f(result)

    @staticmethod
    def from_painted_illustrations(illustrations) -> Painter:
        """Painter From Painted Illustrations

        Creates a painter that draws the painted illustrations in order, from back to front.

        Args:
            illustrations: Graph of PaintedIllustrationList

        Returns:
            Graph: A graph node producing a Painter.
        """
        illustrations_parsed = input_parsers.parse_graph(illustrations)
        result = _internal.painter_from_painted_illustrations_internal(illustrations_parsed)
        return Painter(result)

    @staticmethod
    def mask_path_mosaic(mask, paths, path_scale_transform, brush) -> Painter:
        """Painter Mask Path Mosaic

        Fills the white area of a mask by repeating the given paths drawn with the brush, keeping them inside the mask and from overlapping. Returns a painter with every placed path.

        Args:
            mask: Graph of Composition
            paths: Graph of PathList
            path_scale_transform: Graph of Transform2
            brush: Graph of Brush

        Returns:
            Graph: A graph node producing a Painter.
        """
        mask_parsed = input_parsers.parse_graph(mask)
        paths_parsed = input_parsers.parse_graph(paths)
        path_scale_transform_parsed = input_parsers.parse_graph(path_scale_transform)
        brush_parsed = input_parsers.parse_graph(brush)
        result = _internal.painter_mask_path_mosaic_internal(mask_parsed, paths_parsed, path_scale_transform_parsed, brush_parsed)
        return Painter(result)

    @staticmethod
    def new() -> Painter:
        """Painter New

        Creates a new painter.

        Returns:
            Graph: A graph node producing a Painter.
        """
        result = _internal.painter_new_internal()
        return Painter(result)

    def to_painted_illustrations(self) -> painted_illustration_list.PaintedIllustrationList:
        """Painter To Painted Illustrations

        Gets the list of painted illustrations in this painter, in paint order from back to front.

        Returns:
            Graph: A graph node producing a PaintedIllustrationList.
        """
        painter_parsed = input_parsers.parse_graph(self)
        result = _internal.painter_to_painted_illustrations_internal(painter_parsed)
        from .painted_illustration_list import PaintedIllustrationList
        return PaintedIllustrationList(result)

    def to_svg(self) -> string.String:
        """Painter to SVG

        Exports everything the painter draws as an SVG document. Supports solid brushes and fills only; custom or dashed brushes, custom fills, and erasing return an error.

        Returns:
            Graph: A graph node producing a String.
        """
        painter_parsed = input_parsers.parse_graph(self)
        result = _internal.painter_to_svg_internal(painter_parsed)
        from .string import String
        return String(result)
