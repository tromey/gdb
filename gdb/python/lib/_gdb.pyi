# Copyright (C) 2026 Free Software Foundation, Inc.

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.

from collections.abc import Buffer
from typing import (
    Any,
    Callable,
    Iterator,
    Optional,
    Sequence,
    TypedDict,
    final,
)
from warnings import deprecated

# The kind of callable used when pretty-printing.
_pretty_printer = Callable[[Value], Optional[Any]]

# Frame filters.
_frame_filters = dict[str, Any]

# One entry in a disassembly.
class _disassemble_insn(TypedDict):
    addr: int
    asm: str
    length: int

@final
class Architecture:
    # Methods.
    def disassemble(
        self,
        start_pc: int | Value,
        end_pc: int | Value = ...,
        count: int = ...,
        styling: bool = ...,
    ) -> list[_disassemble_insn]: ...
    def integer_type(self, size: int, signed: bool = ...) -> Type: ...
    def name(self) -> str: ...
    def registers(self, reggroup: str = ...) -> RegisterDescriptorIterator: ...
    def register_groups(self) -> RegisterGroupsIterator: ...
    def void_type(self) -> Type: ...

@final
class Block:
    # Special methods.
    def __iter__(self) -> BlockIterator: ...

    # Read-only properties.
    @property
    def end(self) -> int: ...
    @property
    def global_block(self) -> Optional[Block]: ...
    @property
    def is_global(self) -> Optional[bool]: ...
    @property
    def is_static(self) -> Optional[bool]: ...
    @property
    def ranges(self) -> list[tuple[int, int]]: ...
    @property
    def start(self) -> int: ...
    @property
    def static_block(self) -> Optional[Block]: ...
    @property
    def superblock(self) -> Optional[Block]: ...
    @property
    def subblocks(self) -> list[Block]: ...

    # Methods.
    def is_valid(self) -> bool: ...

@final
class BlockIterator(Iterator[Symbol]):
    # Special methods.
    def __iter__(self) -> BlockIterator: ...
    def __next__(self) -> Symbol: ...

    # Methods.
    def is_valid(self) -> bool: ...

class Breakpoint: ...

class Color:
    # Special methods.
    def __init__(
        self,
        value: None | int | tuple[int, int, int] | str = None,
        color_space: int | None = None,
    ) -> None: ...

    # Methods.
    def escape_sequence(self, is_foreground: bool = ...) -> str: ...

class Command:
    # Special methods.
    def __init__(
        self,
        name: str,
        command_class: int,
        completer_class: int = ...,
        prefix: bool = ...,
    ) -> None: ...

    # Methods.
    def dont_repeat(self) -> None: ...

class Corefile: ...
class Frame: ...

class Function:
    # Special methods.
    def __init__(self, name: str) -> None: ...

@final
class Inferior:
    # Properties.
    arguments: list[str]

    # Read-only properties.
    @property
    def connection(self) -> TargetConnection: ...
    @property
    def connection_num(self) -> int | None: ...
    @property
    def corefile(self) -> Corefile | None: ...
    @property
    def main_name(self) -> str | None: ...
    @property
    def num(self) -> int: ...
    @property
    def pid(self) -> int: ...
    @property
    def progspace(self) -> Progspace: ...
    @property
    def was_attached(self) -> bool: ...

    # Methods.
    def architecture(self) -> Architecture: ...
    def clear_env(self) -> None: ...
    def is_valid(self) -> bool: ...
    def read_memory(self, address: int | Value, length: int | Value) -> memoryview: ...
    def search_memory(
        self, address: int | Value, length: int | Value, pattern: Buffer
    ) -> int | None: ...
    def set_env(self, name: str, value: str) -> None: ...
    def threads(self) -> tuple[InferiorThread, ...]: ...
    def thread_from_handle(self, handle: Buffer | Value) -> InferiorThread | None: ...
    @deprecated
    def thread_from_thread_handle(
        self, handle: Buffer | Value
    ) -> InferiorThread | None: ...
    def write_memory(
        self, address: int | Value, buffer: Buffer, length: int | Value = ...
    ) -> None: ...
    def unset_env(self, name: str) -> None: ...

@final
class InferiorThread:
    # Properties.
    name: str | None

    # Read-only properties.
    @property
    def details(self) -> str | None: ...
    @property
    def global_num(self) -> int: ...
    @property
    def inferior(self) -> Inferior: ...
    @property
    def num(self) -> int: ...
    @property
    def ptid(self) -> tuple[int, int, int]: ...
    @property
    def ptid_string(self) -> str: ...

    # Methods.
    def handle(self) -> bytes: ...
    def is_exited(self) -> bool: ...
    def is_running(self) -> bool: ...
    def is_stopped(self) -> bool: ...
    def is_valid(self) -> bool: ...
    def switch(self) -> None: ...

@final
class LineTable:
    # Special methods.
    def __iter__(self) -> LineTableIterator: ...

    # Methods.
    def has_line(self, line: int) -> bool: ...
    def is_valid(self) -> bool: ...
    def line(self, line: int) -> Optional[tuple[int, ...]]: ...
    def source_lines(self) -> list[int]: ...

@final
class LineTableEntry:
    # Read-only properties.
    @property
    def line(self) -> int: ...
    @property
    def pc(self) -> int: ...

@final
class LineTableIterator(Iterator[LineTableEntry]):
    # Special methods.
    def __iter__(self) -> LineTableIterator: ...
    def __next__(self) -> LineTableEntry: ...

    # Methods.
    def is_valid(self) -> bool: ...

class Membuf(Buffer):
    def __buffer__(self, flags: int) -> memoryview: ...

@final
class Objfile:
    # Properties.
    frame_filters: _frame_filters
    frame_unwinders: list[Any]
    printers: list[_pretty_printer]
    type_printers: list[Any]

    # Read-only properties.
    @property
    def build_id(self) -> Optional[str]: ...
    @property
    def filename(self) -> Optional[str]: ...
    @property
    def is_file(self) -> Optional[bool]: ...
    @property
    def owner(self) -> Optional[Objfile]: ...
    @property
    def progspace(self) -> Progspace: ...
    @property
    def username(self) -> Optional[str]: ...
    @property
    def xmethods(self) -> list[Any]: ...

    # Methods.
    def add_separate_debug_file(self, file_name: str) -> None: ...
    def is_valid(self) -> bool: ...
    def lookup_global_symbol(self, name: str, domain: int = ...) -> Symbol: ...
    def lookup_static_symbol(self, name: str, domain: int = ...) -> Symbol: ...

class Parameter:
    # Special methods.
    def __init__(
        self,
        name: str,
        command_class: int,
        parameter_class: int,
        enum_sequence: Sequence[str] = ...,
    ) -> None: ...

class Progspace: ...

@final
class RegisterDescriptor:
    # Read-only properties.
    @property
    def name(self) -> str: ...

@final
class RegisterDescriptorIterator(Iterator[RegisterDescriptor]):
    # Special methods.
    def __iter__(self) -> RegisterDescriptorIterator: ...
    def __next__(self) -> RegisterDescriptor: ...

    # Methods.
    def find(self, name: str) -> Optional[RegisterDescriptor]: ...

@final
class RegisterGroup:
    # Read-only properties.
    @property
    def name(self) -> str: ...

@final
class RegisterGroupsIterator(Iterator[RegisterGroup]):
    # Special methods.
    def __iter__(self) -> RegisterGroupsIterator: ...
    def __next__(self) -> RegisterGroup: ...

@final
class Symbol:
    # Read-only properties.
    @property
    def addr_class(self) -> int: ...
    @property
    def domain(self) -> int: ...
    @property
    def is_argument(self) -> bool: ...
    @property
    def is_constant(self) -> bool: ...
    @property
    def is_function(self) -> bool: ...
    @property
    def is_variable(self) -> bool: ...
    @property
    def line(self) -> int: ...
    @property
    def linkage_name(self) -> str: ...
    @property
    def name(self) -> str: ...
    @property
    def needs_frame(self) -> bool: ...
    @property
    def print_name(self) -> str: ...
    @property
    def symtab(self) -> Optional[Symtab]: ...
    @property

    # Methods.
    def is_valid(self) -> bool: ...
    def type(self) -> Optional[Type]: ...
    def value(self, frame: Frame = ...) -> Value: ...

@final
class Symtab:
    # Read-only properties.
    @property
    def filename(self) -> str: ...
    @property
    def objfile(self) -> Objfile: ...
    @property
    def producer(self) -> str: ...

    # Methods.
    def fullname(self) -> str: ...
    def global_block(self) -> Block: ...
    def is_valid(self) -> bool: ...
    def linetable(self) -> LineTable: ...
    def source_lines(
        self, first: int = ..., last: int = ..., unstyled: bool = ...
    ) -> Optional[tuple[str, ...]]: ...
    def static_block(self) -> Block: ...

@final
class Symtab_and_line:
    # Read-only properties.
    @property
    def last(self) -> Optional[int]: ...
    @property
    def line(self) -> int: ...
    @property
    def pc(self) -> int: ...
    @property
    def symtab(self) -> Symtab: ...

    # Methods.
    def is_valid(self) -> bool: ...

class TargetConnection: ...

@final
class TuiWindow:
    # Properties.
    title: str

    # Read-only properties.
    @property
    def height(self) -> int: ...
    @property
    def width(self) -> int: ...

    # Methods.
    def erase(self) -> None: ...
    def is_valid(self) -> bool: ...
    def write(self, string: str, full_window: bool = False) -> None: ...

class Type: ...
class Value: ...
class ValuePrinter: ...

# Events
class Event: ...

class BreakpointEvent(StopEvent):
    breakpoint: Breakpoint
    breakpoints: list[Breakpoint]

class ClearObjFilesEvent(Event):
    progspace: Progspace

class ConnectionEvent(Event):
    connection: TargetConnection

class ContinueEvent(ThreadEvent): ...

class CorefileChangedEvent(Event):
    inferior: Inferior

class ExecutableChangedEvent(Event):
    progspace: Progspace
    reload: bool

class ExitedEvent(Event):
    exit_code: Optional[int]
    inferior: Inferior

class FreeObjFileEvent(Event):
    objfile: Objfile

class FreeProgspaceEvent(Event):
    progspace: Progspace

class GdbExitingEvent(Event):
    exit_code: int

class InferiorCallPostEvent(Event):
    address: int
    ptid: tuple[int, int, int]

class InferiorCallPreEvent(Event):
    address: int
    ptid: tuple[int, int, int]

class InferiorDeletedEvent(Event):
    inferior: Inferior

class MemoryChangedEvent(Event):
    address: int
    length: int

class NewInferiorEvent(Event):
    inferior: Inferior

class NewObjFileEvent(Event):
    new_objfile: Objfile

class NewProgspaceEvent(Event):
    progspace: Progspace

class NewThreadEvent(ThreadEvent): ...

class RegisterChangedEvent(Event):
    frame: Frame
    regnum: int

class SelectedContextEvent(Event):
    frame: Frame
    inferior: Inferior
    thread: InferiorThread

class SignalEvent(StopEvent):
    stop_signal: str

class StopEvent(ThreadEvent):
    details: dict[str, Any]

class ThreadEvent(Event):
    inferior_thread: InferiorThread

class ThreadExitedEvent(ThreadEvent): ...

class TuiEnabledEvent(Event):
    enabled: bool

# Global functions.
def inferiors() -> tuple[Inferior, ...]: ...
def lookup_objfile(name: str, by_build_id: bool = ...) -> Objfile: ...
def register_window_type(
    name: str, constructor: Callable[[TuiWindow], Any]
) -> None: ...
def selected_inferior() -> Inferior: ...
