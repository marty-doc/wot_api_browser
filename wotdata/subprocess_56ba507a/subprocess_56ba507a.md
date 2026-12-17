# _subprocess runtime API

- Module: _subprocess
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:55Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### _subprocess

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "CreatePipe(pipe_attrs, size) -> (read_handle, write_handle)\n\nCreate an anonymous pipe, and return handles to the read and\nwrite ends of the pipe.\n\npipe_attrs is ignored internally and can be None.", 
    "kind": "native_callable"
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "CreateProcess(app_name, cmd_line, proc_attrs, thread_attrs,\n               inherit, flags, env_mapping, curdir,\n               startup_info) -> (proc_handle, thread_handle,\n                                 pid, tid)\n\nCreate a new process and its primary thread. The return\nvalue is a tuple of the process handle, thread handle,\nprocess ID, and thread ID.\n\nproc_attrs and thread_attrs are ignored internally and can be None.", 
    "kind": "native_callable"
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "DuplicateHandle(source_proc_handle, source_handle,\n                 target_proc_handle, target_handle, access,\n                 inherit[, options]) -> handle\n\nReturn a duplicate handle object.\n\nThe duplicate handle refers to the same object as the original\nhandle. Therefore, any changes to the object are reflected\nthrough both handles.", 
    "kind": "native_callable"
  }
}

### _subprocess.GetCurrentProcess

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

GetCurrentProcess() -> handle

Return a handle object for the current process.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "GetCurrentProcess() -> handle\n\nReturn a handle object for the current process.", 
    "kind": "native_callable"
  }
}

### _subprocess.GetExitCodeProcess

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

GetExitCodeProcess(handle) -> Exit code

Return the termination status of the specified process.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "GetExitCodeProcess(handle) -> Exit code\n\nReturn the termination status of the specified process.", 
    "kind": "native_callable"
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "GetModuleFileName(module) -> path\n\nReturn the fully-qualified path for the file that contains\nthe specified module. The module must have been loaded by the\ncurrent process.\n\nThe module parameter should be a handle to the loaded module\nwhose path is being requested. If this parameter is 0, \nGetModuleFileName retrieves the path of the executable file\nof the current process.", 
    "kind": "native_callable"
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "GetStdHandle(handle) -> integer\n\nReturn a handle to the specified standard device\n(STD_INPUT_HANDLE, STD_OUTPUT_HANDLE, STD_ERROR_HANDLE).\nThe integer associated with the handle object is returned.", 
    "kind": "native_callable"
  }
}

### _subprocess.GetVersion

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

GetVersion() -> version

Return the version number of the current operating system.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "GetVersion() -> version\n\nReturn the version number of the current operating system.", 
    "kind": "native_callable"
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "TerminateProcess(handle, exit_code) -> None\n\nTerminate the specified process and all of its threads.", 
    "kind": "native_callable"
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "WaitForSingleObject(handle, timeout) -> result\n\nWait until the specified object is in the signaled state or\nthe time-out interval elapses. The timeout value is specified\nin milliseconds.", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:55Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 0 relationships.
