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

from typing import Any, Callable

import gdb

class EventRegistry[_Callback: Callable[..., Any]]:
    def connect(self, function: _Callback) -> None: ...
    def disconnect(self, function: _Callback) -> None: ...

# This one does not take any arguments.
before_prompt: EventRegistry[Callable[[], Any]]

breakpoint_created: EventRegistry[Callable[[gdb.Breakpoint], Any]]
breakpoint_deleted: EventRegistry[Callable[[gdb.Breakpoint], Any]]
breakpoint_modified: EventRegistry[Callable[[gdb.Breakpoint], Any]]
clear_objfiles: EventRegistry[Callable[[gdb.ClearObjFilesEvent], Any]]
connection_removed: EventRegistry[Callable[[gdb.ConnectionEvent], Any]]
cont: EventRegistry[Callable[[gdb.ContinueEvent], Any]]
corefile_changed: EventRegistry[Callable[[gdb.CorefileChangedEvent], Any]]
executable_changed: EventRegistry[Callable[[gdb.ExecutableChangedEvent], Any]]
exited: EventRegistry[Callable[[gdb.ExitedEvent], Any]]
free_objfile: EventRegistry[Callable[[gdb.FreeObjFileEvent], Any]]
free_progspace: EventRegistry[Callable[[gdb.FreeProgspaceEvent], Any]]
gdb_exiting: EventRegistry[Callable[[gdb.GdbExitingEvent], Any]]
inferior_call: EventRegistry[
    Callable[[gdb.InferiorCallPreEvent | gdb.InferiorCallPostEvent], Any]
]
inferior_deleted: EventRegistry[Callable[[gdb.InferiorDeletedEvent], Any]]
memory_changed: EventRegistry[Callable[[gdb.MemoryChangedEvent], Any]]
new_inferior: EventRegistry[Callable[[gdb.NewInferiorEvent], Any]]
new_objfile: EventRegistry[Callable[[gdb.NewObjFileEvent], Any]]
new_progspace: EventRegistry[Callable[[gdb.NewProgspaceEvent], Any]]
new_thread: EventRegistry[Callable[[gdb.ThreadEvent], Any]]
register_changed: EventRegistry[Callable[[gdb.RegisterChangedEvent], Any]]
selected_context: EventRegistry[Callable[[gdb.SelectedContextEvent], Any]]
stop: EventRegistry[Callable[[gdb.StopEvent], Any]]
thread_exited: EventRegistry[Callable[[gdb.ThreadExitedEvent], Any]]
tui_enabled: EventRegistry[Callable[[gdb.TuiEnabledEvent], Any]]
