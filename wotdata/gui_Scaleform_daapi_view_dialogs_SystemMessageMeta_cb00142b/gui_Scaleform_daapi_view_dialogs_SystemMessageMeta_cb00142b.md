# gui.Scaleform.daapi.view.dialogs.SystemMessageMeta runtime API

- Module: gui.Scaleform.daapi.view.dialogs.SystemMessageMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:59Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IDialogMeta", 
    "R", 
    "SESSION_CONTROL_TYPE", 
    "SessionControlAuxData", 
    "SoftException", 
    "SystemMessageMeta", 
    "absolute_import", 
    "backport", 
    "events", 
    "namedtuple"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getEventType", 
    "getViewScopeType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/__init__.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta.getViewScopeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/__init__.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SESSION_CONTROL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AOGAS", 
    "KOREA_PARENTAL_CONTROL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SessionControlAuxData(type, timeoutMS)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "timeoutMS", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SessionControlAuxData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SessionControlAuxData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData.timeoutMS

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SoftException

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

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "cleanUp", 
    "getCancelLabel", 
    "getEventType", 
    "getMessageObject", 
    "getSettings", 
    "getTitle", 
    "getViewScopeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.IDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.cleanUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageMeta.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getCancelLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageMeta.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageMeta.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getMessageObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageMeta.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageMeta.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageMeta.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getViewScopeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageMeta.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta.getViewScopeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SESSION_CONTROL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData.timeoutMS (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.cleanUp (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getCancelLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getMessageObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getViewScopeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.IDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:59Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 21 relationships.
