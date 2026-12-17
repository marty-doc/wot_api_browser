# gui.Scaleform.daapi.view.login.LegalInfoWindow runtime API

- Module: gui.Scaleform.daapi.view.login.LegalInfoWindow
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:37:15Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.login.LegalInfoWindow

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GUI_SETTINGS", 
    "LOG_ERROR", 
    "LegalInfoWindow", 
    "LegalInfoWindowMeta", 
    "R", 
    "absolute_import", 
    "backport", 
    "events", 
    "open"
  ]
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.LOG_ERROR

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

### gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LegalInfoWindow__handleLIWindowHide", 
    "_dispose", 
    "_populate", 
    "getLegalInfo", 
    "onCancelClick", 
    "onWindowClose", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow._LegalInfoWindow__handleLIWindowHide

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow.getLegalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow.onCancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setLegalInfoS", 
    "getLegalInfo", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindowMeta.as_setLegalInfoS

- Kind: method
- Signature: (self, legalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "legalInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LegalInfoWindowMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindowMeta.getLegalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LegalInfoWindowMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindowMeta.onCancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/LegalInfoWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.login.LegalInfoWindow.open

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.login.LegalInfoWindow.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindowMeta.as_setLegalInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindowMeta.getLegalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindowMeta.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow._LegalInfoWindow__handleLIWindowHide (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow.getLegalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow.startListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow.stopListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LegalInfoWindow.LegalInfoWindow — INHERITS → gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LegalInfoWindow — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.login.LegalInfoWindow — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.LegalInfoWindow — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:37:15Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 17 relationships.
