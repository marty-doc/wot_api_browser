# shared_utils.avatar_helpers.VehicleTelemetry runtime API

- Module: shared_utils.avatar_helpers.VehicleTelemetry
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:17Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### shared_utils.avatar_helpers.VehicleTelemetry

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ENABLE_DEBUG_DYNAMICS_INFO", 
    "G", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "ResMgr", 
    "UnicodeFileAdapter", 
    "VehicleTelemetry", 
    "absolute_import", 
    "datetime", 
    "division", 
    "math", 
    "open", 
    "os", 
    "pickle", 
    "print_function", 
    "viewitems", 
    "zlib"
  ]
}

### shared_utils.avatar_helpers.VehicleTelemetry.ENABLE_DEBUG_DYNAMICS_INFO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### shared_utils.avatar_helpers.VehicleTelemetry.G

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### shared_utils.avatar_helpers.VehicleTelemetry.LOG_CODEPOINT_WARNING

- Kind: function
- Signature: (*kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "write", 
    "writelines"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter.write

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/compat/ioCompat.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter.writelines

- Kind: method
- Signature: (self, lines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lines"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/compat/ioCompat.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "DYNAMICS_LOG_DIR", 
    "HEADER_TEMPLATE", 
    "LOG_LINE_TEMPLATE", 
    "NAME_DELIMITER", 
    "_VehicleTelemetry__checkDynLogDir", 
    "_VehicleTelemetry__closeDynamicsLog", 
    "_VehicleTelemetry__generateDynamicsLogName", 
    "_VehicleTelemetry__logDynamics", 
    "_VehicleTelemetry__onStop", 
    "_VehicleTelemetry__openDynamicsLog", 
    "_VehicleTelemetry__writeHeader", 
    "enableVehiclePhysicsTelemetry", 
    "isSimulationComplete", 
    "physicsDebugInfo", 
    "receivePhysicsDebugInfo", 
    "recordVehicleDynamics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__checkDynLogDir

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/avatar_helpers/VehicleTelemetry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__closeDynamicsLog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/avatar_helpers/VehicleTelemetry.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__generateDynamicsLogName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/avatar_helpers/VehicleTelemetry.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__logDynamics

- Kind: method
- Signature: (self, paramNamesMap, snapshots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramNamesMap", 
      "snapshots"
    ], 
    "code_flags": 90115, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/avatar_helpers/VehicleTelemetry.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__onStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/avatar_helpers/VehicleTelemetry.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__openDynamicsLog

- Kind: method
- Signature: (self, refTime, refDist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "refTime", 
      "refDist"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/avatar_helpers/VehicleTelemetry.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__writeHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/avatar_helpers/VehicleTelemetry.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.enableVehiclePhysicsTelemetry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 90179, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/avatar_helpers/VehicleTelemetry.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.isSimulationComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/avatar_helpers/VehicleTelemetry.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.physicsDebugInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry"
}

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.receivePhysicsDebugInfo

- Kind: method
- Signature: (self, info, modifDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "modifDict"
    ], 
    "code_flags": 90179, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/avatar_helpers/VehicleTelemetry.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.recordVehicleDynamics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "scenarioName", 
      "cmd", 
      "rapidModeSpeedup", 
      "saveTextLog"
    ], 
    "code_flags": 90179, 
    "defaults": [
      "1", 
      "False"
    ], 
    "filename": "scripts/client_common/shared_utils/avatar_helpers/VehicleTelemetry.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.open

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Open file and return a stream.  Raise IOError upon failure.

file is either a text or byte string giving the name (and the path
if the file isn't in the current working directory) of the file to
be opened or an integer file descriptor of the file to be
wrapped. (If a file descriptor is given, it is closed when the
returned I/O object is closed, unless closefd is set to False.)

mode is an optional string that specifies the mode in which the file
is opened. It defaults to 'r' which means open for reading in text
mode.  Other common values are 'w' for writing (truncating the file if
it already exists), and 'a' for appending (which on some Unix systems,
means that all writes append to the end of the file regardless of the
current seek position). In text mode, if encoding is not specified the
encoding used is platform dependent. (For reading and writing raw
bytes use binary mode and leave encoding unspecified.) The available
modes are:

========= ===============================================================
Character Meaning
--------- ---------------------------------------------------------------
'r'       open for reading (default)
'w'       open for writing, truncating the file first
'a'       open for writing, appending to the end of the file if it exists
'b'       binary mode
't'       text mode (default)
'+'       open a disk file for updating (reading and writing)
'U'       universal newline mode (for backwards compatibility; unneeded
          for new code)
========= ===============================================================

The default mode is 'rt' (open for reading text). For binary random
access, the mode 'w+b' opens and truncates the file to 0 bytes, while
'r+b' opens the file without truncation.

Python distinguishes between files opened in binary and text modes,
even when the underlying operating system doesn't. Files opened in
binary mode (appending 'b' to the mode argument) return contents as
bytes objects without any decoding. In text mode (the 

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Open file and return a stream.  Raise IOError upon failure.\n\nfile is either a text or byte string giving the name (and the path\nif the file isn't in the current working directory) of the file to\nbe opened or an integer file descriptor of the file to be\nwrapped. (If a file descriptor is given, it is closed when the\nreturned I/O object is closed, unless closefd is set to False.)\n\nmode is an optional string that specifies the mode in which the file\nis opened. It defaults to 'r' which means open for reading in text\nmode.  Other common values are 'w' for writing (truncating the file if\nit already exists), and 'a' for appending (which on some Unix systems,\nmeans that all writes append to the end of the file regardless of the\ncurrent seek position). In text mode, if encoding is not specified the\nencoding used is platform dependent. (For reading and writing raw\nbytes use binary mode and leave encoding unspecified.) The available\nmodes are:\n\n========= ===============================================================\nCharacter Meaning\n--------- ---------------------------------------------------------------\n'r'       open for reading (default)\n'w'       open for writing, truncating the file first\n'a'       open for writing, appending to the end of the file if it exists\n'b'       binary mode\n't'       text mode (default)\n'+'       open a disk file for updating (reading and writing)\n'U'       universal newline mode (for backwards compatibility; unneeded\n          for new code)\n========= ===============================================================\n\nThe default mode is 'rt' (open for reading text). For binary random\naccess, the mode 'w+b' opens and truncates the file to 0 bytes, while\n'r+b' opens the file without truncation.\n\nPython distinguishes between files opened in binary and text modes,\neven when the underlying operating system doesn't. Files opened in\nbinary mode (appending 'b' to the mode argument) return contents as\nbytes objects without any decoding. In text mode (the ", 
    "kind": "native_callable"
  }
}

### shared_utils.avatar_helpers.VehicleTelemetry.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter — DECLARES_METHOD → shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter.write (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter — DECLARES_METHOD → shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter.writelines (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.UnicodeFileAdapter — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry — DECLARES_METHOD → shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__checkDynLogDir (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry — DECLARES_METHOD → shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__closeDynamicsLog (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry — DECLARES_METHOD → shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__generateDynamicsLogName (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry — DECLARES_METHOD → shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__logDynamics (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry — DECLARES_METHOD → shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__onStop (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry — DECLARES_METHOD → shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__openDynamicsLog (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry — DECLARES_METHOD → shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry._VehicleTelemetry__writeHeader (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry — DECLARES_METHOD → shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.enableVehiclePhysicsTelemetry (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry — DECLARES_METHOD → shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.isSimulationComplete (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry — DECLARES_METHOD → shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.receivePhysicsDebugInfo (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry — DECLARES_METHOD → shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.recordVehicleDynamics (Runtime class dictionary)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry — DECLARES_PROPERTY → shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry.physicsDebugInfo (Runtime property descriptor)
- shared_utils.avatar_helpers.VehicleTelemetry.VehicleTelemetry — INHERITS → __builtin__.object (Runtime class __bases__)
- shared_utils.avatar_helpers.VehicleTelemetry — IMPORTS → ResMgr (Runtime module namespace reference)
- shared_utils.avatar_helpers.VehicleTelemetry — IMPORTS → datetime (Runtime module namespace reference)
- shared_utils.avatar_helpers.VehicleTelemetry — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- shared_utils.avatar_helpers.VehicleTelemetry — IMPORTS → math (Runtime module namespace reference)
- shared_utils.avatar_helpers.VehicleTelemetry — IMPORTS → os (Runtime module namespace reference)
- shared_utils.avatar_helpers.VehicleTelemetry — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:17Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 22 relationships.
