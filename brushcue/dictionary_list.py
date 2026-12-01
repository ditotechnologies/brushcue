# (c) Dito Technologies LLC. Auto-generated. Do not modify directly.
# hash: 338f29749208b5707623618d0fee26973cc7483457cd3b31a9538780cd8be0bd
# generated from templates/py_type.jinja

from __future__ import annotations

from .list import List


class DictionaryList(List):
    """List of Dictionarys"""

    def __init__(self, inner, resolved_type=None):
        from .dictionary import Dictionary
        super().__init__(inner, Dictionary if resolved_type is None else resolved_type)

    def execute(self, context):
        return self._inner.execute(context)
