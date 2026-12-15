"""Private graph-wrapper support for the generated typed API."""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal, TypeVar, overload

from . import _py as _internal

if TYPE_CHECKING:
    from .list import List
    from .object import Object


def unwrap_graph(value: _GraphWrapper | _internal.Graph) -> _internal.Graph:
    if isinstance(value, _GraphWrapper):
        return value._inner
    if isinstance(value, _internal.Graph):
        return value
    raise TypeError(f"Expected Graph, got {type(value)}")


class _GraphWrapper:
    """Base class for generated graph types; not part of the public API."""

    def __init__(
        self,
        inner: _internal.Graph,
        resolved_type: type[_GraphWrapper] | None = None,
    ):
        self._inner = unwrap_graph(inner)
        self._resolved_type = type(self) if resolved_type is None else resolved_type

    def persistent_id(self) -> int:
        return self._inner.persistent_id()

    def execute(self, context: _internal.Context) -> _internal.Type:
        return self._inner.execute(context)


def as_graph_wrapper(value) -> _GraphWrapper:
    """Return `value` as a typed graph wrapper, turning plain Python values into constants."""
    if isinstance(value, _GraphWrapper):
        return value
    # bool is a subclass of int, so it has to be checked first.
    if isinstance(value, bool):
        from .bool import Bool

        return Bool(_internal.bool_constant_internal(value))
    if isinstance(value, int):
        from .int import Int

        return Int(_internal.int_constant_internal(value))
    if isinstance(value, float):
        from .float import Float

        return Float(_internal.float_constant_internal(value))
    if isinstance(value, str):
        from .string import String

        return String(_internal.string_constant_internal(value))
    raise TypeError(f"Expected a typed graph or a plain value, got {type(value)}")


def graph_type_name(value) -> str:
    """The BrushCue type name of a typed graph or plain Python value, e.g. `Bounds2f`."""
    from .list import List

    wrapper = as_graph_wrapper(value)
    # Generic `List` wrappers carry their item type; concrete list classes name themselves.
    if type(wrapper) is List:
        return f"{wrapper._resolved_type.__name__}List"
    return type(wrapper).__name__


_ObjectT = TypeVar("_ObjectT", bound="Object")
_GraphT = TypeVar("_GraphT", bound="_GraphWrapper")


@overload
def resolve_output_graph(
    inner: _internal.Graph,
    source: _GraphT,
    output_type: Literal["Any"],
) -> _GraphT: ...


@overload
def resolve_output_graph(
    inner: _internal.Graph,
    source: List[_ObjectT],
    output_type: Literal["Object"],
) -> _ObjectT: ...


@overload
def resolve_output_graph(
    inner: _internal.Graph,
    source: _ObjectT,
    output_type: Literal["Object"],
) -> _ObjectT: ...


@overload
def resolve_output_graph(
    inner: _internal.Graph,
    source: List[_ObjectT],
    output_type: Literal["List"],
) -> List[_ObjectT]: ...


@overload
def resolve_output_graph(
    inner: _internal.Graph,
    source: _ObjectT,
    output_type: Literal["List"],
) -> List[_ObjectT]: ...


def resolve_output_graph(
    inner: _internal.Graph,
    source: _GraphWrapper,
    output_type: str,
) -> _GraphWrapper:
    if isinstance(source, _internal.Graph):
        raise TypeError(
            "A generic output can only be resolved from a typed graph wrapper"
        )
    source = as_graph_wrapper(source)

    resolved_type = source._resolved_type
    if output_type == "Any":
        return type(source)(inner, resolved_type)
    if output_type == "Object":
        return resolved_type(inner)
    if output_type == "List":
        from .list import List

        return List(inner, resolved_type)
    raise ValueError(f"Unsupported generic output type: {output_type}")


def ensure_same_graph_type(*values: _GraphWrapper) -> None:
    if not values:
        return
    for value in values:
        if isinstance(value, _internal.Graph):
            raise TypeError("Generic branches must be typed graph wrappers")
    values = tuple(as_graph_wrapper(value) for value in values)
    expected = (type(values[0]), values[0]._resolved_type)
    for value in values[1:]:
        if (type(value), value._resolved_type) != expected:
            raise TypeError(
                "Generic branches must have the same graph type; "
                f"found {type(values[0]).__name__} and {type(value).__name__}"
            )


class Project:
    """A Python façade for a Rust graph project."""

    def __init__(self, inner: _internal.Project | None = None):
        self._inner = _internal.Project() if inner is None else inner

    def add_graph(self, graph: _GraphWrapper | _internal.Graph) -> Project:
        return Project(self._inner.add_graph(unwrap_graph(graph)))

    def execute(self, context: _internal.Context, graph_id: int) -> _internal.Type:
        return self._inner.execute(context, graph_id)
