/* Python DAP interpreter

   Copyright (C) 2022-2026 Free Software Foundation, Inc.

   This file is part of GDB.

   This program is free software; you can redistribute it and/or modify
   it under the terms of the GNU General Public License as published by
   the Free Software Foundation; either version 3 of the License, or
   (at your option) any later version.

   This program is distributed in the hope that it will be useful,
   but WITHOUT ANY WARRANTY; without even the implied warranty of
   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
   GNU General Public License for more details.

   You should have received a copy of the GNU General Public License
   along with this program.  If not, see <http://www.gnu.org/licenses/>.  */

#include "python-internal.h"
#include "interps.h"
#include "cli-out.h"
#include "ui.h"


/* An output file that line-buffers and passes output to the DAP
   code.  */
class dap_output_file : public ui_file
{
public:
  ~dap_output_file () override = default;

  void write (const char *buf, long length_buf) override;
  void flush () override;

private:

  /* Write the first N characters from M_DATA via Python.  Updates
     M_DATA.  */
  void write_chars (size_t n);

  /* The buffered data.  */
  std::string m_data;
};

void
dap_output_file::write (const char *buf, long length_buf)
{
  if (length_buf == 0)
    return;

  m_data.append (buf, length_buf);
  if (size_t last_nl = m_data.rfind ('\n');
      last_nl != std::string::npos)
    write_chars (last_nl + 1);
}

void
dap_output_file::flush ()
{
  if (!m_data.empty ())
    write_chars (m_data.length ());
}

void
dap_output_file::write_chars (size_t n)
{
  gdbpy_enter enter_py;

  gdbpy_ref<> dap_module (PyImport_ImportModule ("gdb.dap.events"));
  if (dap_module == nullptr)
    gdbpy_handle_exception ();

  gdbpy_ref<> func (PyObject_GetAttrString (dap_module.get (), "gdb_output"));
  if (func == nullptr)
    gdbpy_handle_exception ();

  gdbpy_ref<> str
    = host_string_to_python_string (std::string_view (m_data).substr (0, n));
  m_data = m_data.erase (0, n);
  if (str == nullptr)
    gdbpy_handle_exception ();

  gdbpy_ref<> result_obj = gdbpy_object_call_function_obj_args (func, str);
  if (result_obj == nullptr)
    gdbpy_handle_exception ();
}

class dap_interp final : public interp
{
public:

  explicit dap_interp (const char *name)
    : interp (name)
  {
    m_ui_out = std::make_unique<cli_ui_out> (m_stdout.get ());
  }

  ~dap_interp () override = default;

  void do_init (bool top_level) override;

  void suspend () override
  {
  }

  void resume () override
  {
  }

  void exec (const char *command) override
  {
    /* Just ignore it.  */
  }

  ui_out *interp_ui_out () override
  {
    return m_ui_out.get ();
  }

  void pre_command_loop () override;

  bool supports_new_ui () const override
  { return false; }

private:

  std::unique_ptr<ui_out> m_ui_out;
};


/* Call function FN_NAME from module gdb.dap. */

static void
call_dap_fn (const char *fn_name)
{
  gdbpy_enter enter_py;

  gdbpy_ref<> dap_module (PyImport_ImportModule ("gdb.dap"));
  if (dap_module == nullptr)
    gdbpy_handle_exception ();

  gdbpy_ref<> func (PyObject_GetAttrString (dap_module.get (), fn_name));
  if (func == nullptr)
    gdbpy_handle_exception ();

  gdbpy_ref<> result_obj (PyObject_CallObject (func.get (), nullptr));
  if (result_obj == nullptr)
    gdbpy_handle_exception ();
}

void
dap_interp::do_init (bool top_level)
{
#if CXX_STD_THREAD
  call_dap_fn ("run");

  current_ui->input_fd = -1;
  current_ui->m_input_interactive_p = false;

  /* All gdb output should be controlled by DAP.  */
  current_ui->replace_output_streams (std::make_unique<dap_output_file> (),
				      std::make_unique<dap_output_file> (),
				      std::make_unique<dap_output_file> ());
#else
  error (_("GDB was compiled without threading, which DAP requires"));
#endif
}

void
dap_interp::pre_command_loop ()
{
  call_dap_fn ("pre_command_loop");
}

INIT_GDB_FILE (py_interp)
{
  /* The dap code uses module typing, available starting python 3.5.  */
#if PY_VERSION_HEX >= 0x03050000
  interp_factory_register ("dap", [] (const char *name) -> interp *
    {
      return new dap_interp (name);
    });
#endif
}
