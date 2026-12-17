# subprocess runtime API

- Module: subprocess
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:33Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### subprocess

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "CREATE_NEW_CONSOLE", 
    "CREATE_NEW_PROCESS_GROUP", 
    "CalledProcessError", 
    "MAXFD", 
    "PIPE", 
    "Popen", 
    "STARTF_USESHOWWINDOW", 
    "STARTF_USESTDHANDLES", 
    "STARTUPINFO", 
    "STDOUT", 
    "STD_ERROR_HANDLE", 
    "STD_INPUT_HANDLE", 
    "STD_OUTPUT_HANDLE", 
    "SW_HIDE", 
    "_active", 
    "_args_from_interpreter_flags", 
    "_cleanup", 
    "_demo_posix", 
    "_demo_windows", 
    "_eintr_retry_call", 
    "_subprocess", 
    "call", 
    "check_call", 
    "check_output", 
    "errno", 
    "gc", 
    "list2cmdline", 
    "msvcrt", 
    "mswindows", 
    "os", 
    "pywintypes", 
    "signal", 
    "sys", 
    "threading", 
    "traceback", 
    "types"
  ]
}

### subprocess.CREATE_NEW_CONSOLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### subprocess.CREATE_NEW_PROCESS_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### subprocess.CalledProcessError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### subprocess.MAXFD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### subprocess.PIPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### subprocess.Popen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_child_created", 
    "_communicate", 
    "_execute_child", 
    "_find_w9xpopen", 
    "_get_handles", 
    "_internal_poll", 
    "_make_inheritable", 
    "_readerthread", 
    "_translate_newlines", 
    "communicate", 
    "kill", 
    "poll", 
    "send_signal", 
    "terminate", 
    "wait"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### subprocess.Popen._communicate

- Kind: method
- Signature: (self, input)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "subprocess.Popen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "input"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess.Popen._execute_child

- Kind: method
- Signature: (self, args, executable, preexec_fn, close_fds, cwd, env, universal_newlines, startupinfo, creationflags, shell, to_close, p2cread, p2cwrite, c2pread, c2pwrite, errread, errwrite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "subprocess.Popen", 
  "signature_details": {
    "arg_count": 18, 
    "argument_names": [
      "self", 
      "args", 
      "executable", 
      "preexec_fn", 
      "close_fds", 
      "cwd", 
      "env", 
      "universal_newlines", 
      "startupinfo", 
      "creationflags", 
      "shell", 
      "to_close", 
      "p2cread", 
      "p2cwrite", 
      "c2pread", 
      "c2pwrite", 
      "errread", 
      "errwrite"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess.Popen._find_w9xpopen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "subprocess.Popen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess.Popen._get_handles

- Kind: method
- Signature: (self, stdin, stdout, stderr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "subprocess.Popen", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "stdin", 
      "stdout", 
      "stderr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess.Popen._internal_poll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "subprocess.Popen", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "_deadstate", 
      "_WaitForSingleObject", 
      "_WAIT_OBJECT_0", 
      "_GetExitCodeProcess"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.builtin_function_or_method>", 
      "0", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess.Popen._make_inheritable

- Kind: method
- Signature: (self, handle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "subprocess.Popen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess.Popen._readerthread

- Kind: method
- Signature: (self, fh, buffer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "subprocess.Popen", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fh", 
      "buffer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess.Popen._translate_newlines

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "subprocess.Popen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess.Popen.communicate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "subprocess.Popen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "input"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess.Popen.kill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "subprocess.Popen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess.Popen.poll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "subprocess.Popen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess.Popen.send_signal

- Kind: method
- Signature: (self, sig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "subprocess.Popen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess.Popen.terminate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "subprocess.Popen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess.Popen.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "subprocess.Popen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess.STARTF_USESHOWWINDOW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### subprocess.STARTF_USESTDHANDLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### subprocess.STARTUPINFO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "dwFlags", 
    "hStdError", 
    "hStdInput", 
    "hStdOutput", 
    "wShowWindow"
  ], 
  "bases": []
}

### subprocess.STDOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### subprocess.STD_ERROR_HANDLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### subprocess.STD_INPUT_HANDLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### subprocess.STD_OUTPUT_HANDLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### subprocess.SW_HIDE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### subprocess._args_from_interpreter_flags

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess._cleanup

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess._demo_posix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 1282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess._demo_windows

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 1323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess._eintr_retry_call

- Kind: function
- Signature: (func, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### subprocess.call

- Kind: function
- Signature: (*popenargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### subprocess.check_call

- Kind: function
- Signature: (*popenargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### subprocess.check_output

- Kind: function
- Signature: (*popenargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### subprocess.list2cmdline

- Kind: function
- Signature: (seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seq"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/subprocess.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### subprocess.mswindows

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### subprocess.pywintypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "error"
  ], 
  "bases": []
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- subprocess.CalledProcessError — INHERITS → exceptions.Exception (Runtime class __bases__)
- subprocess.Popen — DECLARES_METHOD → subprocess.Popen._communicate (Runtime class dictionary)
- subprocess.Popen — DECLARES_METHOD → subprocess.Popen._execute_child (Runtime class dictionary)
- subprocess.Popen — DECLARES_METHOD → subprocess.Popen._find_w9xpopen (Runtime class dictionary)
- subprocess.Popen — DECLARES_METHOD → subprocess.Popen._get_handles (Runtime class dictionary)
- subprocess.Popen — DECLARES_METHOD → subprocess.Popen._internal_poll (Runtime class dictionary)
- subprocess.Popen — DECLARES_METHOD → subprocess.Popen._make_inheritable (Runtime class dictionary)
- subprocess.Popen — DECLARES_METHOD → subprocess.Popen._readerthread (Runtime class dictionary)
- subprocess.Popen — DECLARES_METHOD → subprocess.Popen._translate_newlines (Runtime class dictionary)
- subprocess.Popen — DECLARES_METHOD → subprocess.Popen.communicate (Runtime class dictionary)
- subprocess.Popen — DECLARES_METHOD → subprocess.Popen.kill (Runtime class dictionary)
- subprocess.Popen — DECLARES_METHOD → subprocess.Popen.poll (Runtime class dictionary)
- subprocess.Popen — DECLARES_METHOD → subprocess.Popen.send_signal (Runtime class dictionary)
- subprocess.Popen — DECLARES_METHOD → subprocess.Popen.terminate (Runtime class dictionary)
- subprocess.Popen — DECLARES_METHOD → subprocess.Popen.wait (Runtime class dictionary)
- subprocess.Popen — INHERITS → __builtin__.object (Runtime class __bases__)
- subprocess — IMPORTS → _subprocess (Runtime module namespace reference)
- subprocess — IMPORTS → errno (Runtime module namespace reference)
- subprocess — IMPORTS → gc (Runtime module namespace reference)
- subprocess — IMPORTS → msvcrt (Runtime module namespace reference)
- subprocess — IMPORTS → os (Runtime module namespace reference)
- subprocess — IMPORTS → signal (Runtime module namespace reference)
- subprocess — IMPORTS → sys (Runtime module namespace reference)
- subprocess — IMPORTS → threading (Runtime module namespace reference)
- subprocess — IMPORTS → traceback (Runtime module namespace reference)
- subprocess — IMPORTS → types (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:33Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 26 relationships.
