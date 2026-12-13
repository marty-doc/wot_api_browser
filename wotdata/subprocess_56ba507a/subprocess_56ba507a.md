# _subprocess runtime API

- Module: _subprocess
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:36:59Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### _subprocess

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "CREATE_NEW_CONSOLE", 
    "CREATE_NEW_PROCESS_GROUP", 
    "CreatePipe", 
    "CreateProcess", 
    "DUPLICATE_SAME_ACCESS", 
    "DuplicateHandle", 
    "GetCurrentProcess", 
    "GetExitCodeProcess", 
    "GetModuleFileName", 
    "GetStdHandle", 
    "GetVersion", 
    "INFINITE", 
    "STARTF_USESHOWWINDOW", 
    "STARTF_USESTDHANDLES", 
    "STD_ERROR_HANDLE", 
    "STD_INPUT_HANDLE", 
    "STD_OUTPUT_HANDLE", 
    "STILL_ACTIVE", 
    "SW_HIDE", 
    "TerminateProcess", 
    "WAIT_OBJECT_0", 
    "WaitForSingleObject"
  ]
}

### _subprocess.CREATE_NEW_CONSOLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _subprocess.CREATE_NEW_PROCESS_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _subprocess.CreatePipe

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

CreatePipe(pipe_attrs, size) -> (read_handle, write_handle)

Create an anonymous pipe, and return handles to the read and
write ends of the pipe.

pipe_attrs is ignored internally and can be None.

Attributes JSON:
{
  "callable": true
}

### _subprocess.CreateProcess

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

CreateProcess(app_name, cmd_line, proc_attrs, thread_attrs,
               inherit, flags, env_mapping, curdir,
               startup_info) -> (proc_handle, thread_handle,
                                 pid, tid)

Create a new process and its primary thread. The return
value is a tuple of the process handle, thread handle,
process ID, and thread ID.

proc_attrs and thread_attrs are ignored internally and can be None.

Attributes JSON:
{
  "callable": true
}

### _subprocess.DUPLICATE_SAME_ACCESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _subprocess.DuplicateHandle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

DuplicateHandle(source_proc_handle, source_handle,
                 target_proc_handle, target_handle, access,
                 inherit[, options]) -> handle

Return a duplicate handle object.

The duplicate handle refers to the same object as the original
handle. Therefore, any changes to the object are reflected
through both handles.

Attributes JSON:
{
  "callable": true
}

### _subprocess.GetCurrentProcess

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

GetCurrentProcess() -> handle

Return a handle object for the current process.

Attributes JSON:
{
  "callable": true
}

### _subprocess.GetExitCodeProcess

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

GetExitCodeProcess(handle) -> Exit code

Return the termination status of the specified process.

Attributes JSON:
{
  "callable": true
}

### _subprocess.GetModuleFileName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

GetModuleFileName(module) -> path

Return the fully-qualified path for the file that contains
the specified module. The module must have been loaded by the
current process.

The module parameter should be a handle to the loaded module
whose path is being requested. If this parameter is 0, 
GetModuleFileName retrieves the path of the executable file
of the current process.

Attributes JSON:
{
  "callable": true
}

### _subprocess.GetStdHandle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

GetStdHandle(handle) -> integer

Return a handle to the specified standard device
(STD_INPUT_HANDLE, STD_OUTPUT_HANDLE, STD_ERROR_HANDLE).
The integer associated with the handle object is returned.

Attributes JSON:
{
  "callable": true
}

### _subprocess.GetVersion

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

GetVersion() -> version

Return the version number of the current operating system.

Attributes JSON:
{
  "callable": true
}

### _subprocess.INFINITE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _subprocess.STARTF_USESHOWWINDOW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _subprocess.STARTF_USESTDHANDLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _subprocess.STD_ERROR_HANDLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _subprocess.STD_INPUT_HANDLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _subprocess.STD_OUTPUT_HANDLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _subprocess.STILL_ACTIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _subprocess.SW_HIDE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _subprocess.TerminateProcess

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

TerminateProcess(handle, exit_code) -> None

Terminate the specified process and all of its threads.

Attributes JSON:
{
  "callable": true
}

### _subprocess.WAIT_OBJECT_0

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _subprocess.WaitForSingleObject

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

WaitForSingleObject(handle, timeout) -> result

Wait until the specified object is in the signaled state or
the time-out interval elapses. The timeout value is specified
in milliseconds.

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:59Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 0 relationships.
