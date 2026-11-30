# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 13cac9d7c8ed8f1a689eeaee33a9277832d09cbfba23e0c5a18c648d0a2047e2
# generated from templates/py_type.jinja

from __future__ import annotations

from typing import TYPE_CHECKING

from . import _py as _internal, input_parsers
from .object import Object

if TYPE_CHECKING:
    from . import character
    from . import character_list
    from . import string_list


class String(Object):
    """a string"""

    def execute(self, context):
        return self._inner.execute(context).as_string()

    def list_directory(self, recursive) -> string_list.StringList:
        """List Directory

        Lists the paths of all files in a directory relative to the project root, optionally recursing into subdirectories.

        Args:
            recursive: Graph of Bool

        Returns:
            Graph: A graph node producing a StringList.
        """
        path_parsed = input_parsers.parse_string_graph(self)
        recursive_parsed = input_parsers.parse_bool_graph(recursive)
        result = _internal.list_directory_internal(path_parsed, recursive_parsed)
        from .string_list import StringList
        return StringList(result)

    def to_character(self) -> character.Character:
        """String to Character

        Converts a string containing exactly one character to a character.

        Returns:
            Graph: A graph node producing a Character.
        """
        string_parsed = input_parsers.parse_string_graph(self)
        result = _internal.string_to_character_internal(string_parsed)
        from .character import Character
        return Character(result)

    def to_character_list(self) -> character_list.CharacterList:
        """String to Character List

        Splits a string into a list of its characters.

        Returns:
            Graph: A graph node producing a CharacterList.
        """
        string_parsed = input_parsers.parse_string_graph(self)
        result = _internal.string_to_character_list_internal(string_parsed)
        from .character_list import CharacterList
        return CharacterList(result)
