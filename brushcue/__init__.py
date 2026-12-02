# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 2d81d0109b32b680cd1b8054c6608157d32ee5949afe3d88de4260d835c6b046
# generated from templates/py_brushcue_init.jinja

from __future__ import annotations

"""Typed Python bindings for BrushCue graph construction."""

from . import _py as _internal
from ._graph import Project
from .fn import brushcue_fn
from ._py import (
    Bounds,
    Context,
    ImageRecipe,
    MovieRecipe,
    TypeDefinition,
)
from . import input_parsers

def float_list_empty() -> FloatList:
    result = _internal.float_list_empty_internal()
    from .float_list import FloatList
    return FloatList(result)


def int_list_empty() -> IntList:
    result = _internal.int_list_empty_internal()
    from .int_list import IntList
    return IntList(result)


def null_value() -> Null:
    result = _internal.null_value_internal()
    from .null import Null
    return Null(result)


def point2f_list_empty() -> Point2fList:
    result = _internal.point2f_list_empty_internal()
    from .point2f_list import Point2fList
    return Point2fList(result)


def point2i_list_empty() -> Point2iList:
    result = _internal.point2i_list_empty_internal()
    from .point2i_list import Point2iList
    return Point2iList(result)


def string_list_empty() -> StringList:
    result = _internal.string_list_empty_internal()
    from .string_list import StringList
    return StringList(result)


from .bool import Bool

from .bounds2f import Bounds2f

from .bounds2f_list import Bounds2fList

from .bounds2i import Bounds2i

from .bounds2i_list import Bounds2iList

from .brush import Brush

from .brush_list import BrushList

from .bytes import Bytes

from .bytes_list import BytesList

from .character import Character

from .character_list import CharacterList

from .color_profile import ColorProfile

from .color_profile_list import ColorProfileList

from .color_representation import ColorRepresentation

from .color_representation_list import ColorRepresentationList

from .composition import Composition

from .composition_list import CompositionList

from .curve import Curve

from .curve_list import CurveList

from .dictionary import Dictionary

from .dictionary_list import DictionaryList

from .fill import Fill

from .float import Float

from .float_list import FloatList

from .font import Font

from .image import Image

from .image_list import ImageList

from .int import Int

from .int_list import IntList

from .l_m_s_a import LMSA

from .null import Null

from .ok_lab_a import OkLabA

from .ok_lab_color import OkLabColor

from .ok_lab_color_list import OkLabColorList

from .ok_lab_hist import OkLabHist

from .ok_lab_hist_list import OkLabHistList

from .ok_lch_a import OkLchA

from .painted_illustration import PaintedIllustration

from .painted_illustration_list import PaintedIllustrationList

from .painter import Painter

from .painter_list import PainterList

from .path import Path

from .path_command import PathCommand

from .path_command_list import PathCommandList

from .path_list import PathList

from .pixel_encoding import PixelEncoding

from .pixel_encoding_list import PixelEncodingList

from .point2f import Point2f

from .point2f_list import Point2fList

from .point2i import Point2i

from .point2i_list import Point2iList

from .profiled_color import ProfiledColor

from .profiled_color_list import ProfiledColorList

from .r_g_b_a_color import RGBAColor

from .r_g_b_a_color_list import RGBAColorList

from .r_g_b_color import RGBColor

from .r_g_b_color_list import RGBColorList

from .render_style import RenderStyle

from .render_style_list import RenderStyleList

from .sequence import Sequence

from .sequence_list import SequenceList

from .string import String

from .string_list import StringList

from .styled_character import StyledCharacter

from .styled_character_list import StyledCharacterList

from .styled_string import StyledString

from .transform2 import Transform2

from .transform2_list import Transform2List

from .vector2f import Vector2f

from .vector2f_list import Vector2fList

from .vector2i import Vector2i

from .vector2i_list import Vector2iList

from .vector3f import Vector3f

from .vector3f_list import Vector3fList

from .void import Void

from .x_y_z import XYZ

from .x_y_z_a import XYZA

from .x_y_z_list import XYZList

from .any_graph import AnyGraph

from .list import List

from .object import Object


from ._operators import setup_operators

setup_operators()

__all__ = [
    "Context", "Project", "brushcue_fn", "ImageRecipe", "MovieRecipe", "Bounds", "TypeDefinition",

    "float_list_empty",

    "int_list_empty",

    "null_value",

    "point2f_list_empty",

    "point2i_list_empty",

    "string_list_empty",

    "Bool",

    "Bounds2f",

    "Bounds2fList",

    "Bounds2i",

    "Bounds2iList",

    "Brush",

    "BrushList",

    "Bytes",

    "BytesList",

    "Character",

    "CharacterList",

    "ColorProfile",

    "ColorProfileList",

    "ColorRepresentation",

    "ColorRepresentationList",

    "Composition",

    "CompositionList",

    "Curve",

    "CurveList",

    "Dictionary",

    "DictionaryList",

    "Fill",

    "Float",

    "FloatList",

    "Font",

    "Image",

    "ImageList",

    "Int",

    "IntList",

    "LMSA",

    "Null",

    "OkLabA",

    "OkLabColor",

    "OkLabColorList",

    "OkLabHist",

    "OkLabHistList",

    "OkLchA",

    "PaintedIllustration",

    "PaintedIllustrationList",

    "Painter",

    "PainterList",

    "Path",

    "PathCommand",

    "PathCommandList",

    "PathList",

    "PixelEncoding",

    "PixelEncodingList",

    "Point2f",

    "Point2fList",

    "Point2i",

    "Point2iList",

    "ProfiledColor",

    "ProfiledColorList",

    "RGBAColor",

    "RGBAColorList",

    "RGBColor",

    "RGBColorList",

    "RenderStyle",

    "RenderStyleList",

    "Sequence",

    "SequenceList",

    "String",

    "StringList",

    "StyledCharacter",

    "StyledCharacterList",

    "StyledString",

    "Transform2",

    "Transform2List",

    "Vector2f",

    "Vector2fList",

    "Vector2i",

    "Vector2iList",

    "Vector3f",

    "Vector3fList",

    "Void",

    "XYZ",

    "XYZA",

    "XYZList",

    "AnyGraph",

    "List",

    "Object",
]
