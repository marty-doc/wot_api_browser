# messenger.proto.xmpp.log_output runtime API

- Module: messenger.proto.xmpp.log_output
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:34Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.log_output

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CLIENT_LOG_AREA", 
    "CLIENT_LOG_AREA_NAMES", 
    "ConsoleLogOutput", 
    "ILogOutput", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "_LogOutputDecorator", 
    "absolute_import", 
    "g_logOutput", 
    "viewitems", 
    "viewvalues"
  ]
}

### messenger.proto.xmpp.log_output.CLIENT_LOG_AREA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BLOCK_LIST", 
    "CONNECTION", 
    "GENERIC", 
    "GLOOX_SOURCE", 
    "GLOOX_XML", 
    "GROUP", 
    "LOGIN", 
    "MESSAGE", 
    "OBSOLETE", 
    "PY_WRAPPER", 
    "RESOURCE", 
    "ROSTER", 
    "SETTINGS", 
    "SUBSCRIPTION", 
    "SYNC", 
    "TOKEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.log_output.ConsoleLogOutput

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ConsoleLogOutput__makeHeader", 
    "debug", 
    "error", 
    "warning"
  ], 
  "bases": [
    "messenger.proto.xmpp.log_output.ILogOutput"
  ]
}

### messenger.proto.xmpp.log_output.ConsoleLogOutput._ConsoleLogOutput__makeHeader

- Kind: method
- Signature: (self, area, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output.ConsoleLogOutput", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "area", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/log_output.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.log_output.ConsoleLogOutput.debug

- Kind: method
- Signature: (self, area, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output.ConsoleLogOutput", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "area", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/log_output.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.log_output.ConsoleLogOutput.error

- Kind: method
- Signature: (self, area, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output.ConsoleLogOutput", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "area", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/log_output.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.log_output.ConsoleLogOutput.warning

- Kind: method
- Signature: (self, area, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output.ConsoleLogOutput", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "area", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/log_output.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.log_output.ILogOutput

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "clear", 
    "debug", 
    "error", 
    "warning"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.xmpp.log_output.ILogOutput.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output.ILogOutput", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/log_output.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.log_output.ILogOutput.debug

- Kind: method
- Signature: (self, area, message, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output.ILogOutput", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "area", 
      "message"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/log_output.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.log_output.ILogOutput.error

- Kind: method
- Signature: (self, area, message, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output.ILogOutput", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "area", 
      "message"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/log_output.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.log_output.ILogOutput.warning

- Kind: method
- Signature: (self, area, message, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output.ILogOutput", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "area", 
      "message"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/log_output.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.log_output.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.xmpp.log_output.LOG_ERROR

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

### messenger.proto.xmpp.log_output.LOG_WARNING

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

### messenger.proto.xmpp.log_output._LogOutputDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LogOutputDecorator__outputs", 
    "addOutput", 
    "clear", 
    "debug", 
    "error", 
    "getOutput", 
    "removeOutput", 
    "warning"
  ], 
  "bases": [
    "messenger.proto.xmpp.log_output.ILogOutput"
  ]
}

### messenger.proto.xmpp.log_output._LogOutputDecorator.addOutput

- Kind: method
- Signature: (self, name, output)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "output"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/log_output.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.log_output._LogOutputDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/log_output.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.log_output._LogOutputDecorator.debug

- Kind: method
- Signature: (self, area, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "area", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/log_output.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.log_output._LogOutputDecorator.error

- Kind: method
- Signature: (self, area, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "area", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/log_output.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.log_output._LogOutputDecorator.getOutput

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/log_output.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.log_output._LogOutputDecorator.removeOutput

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/log_output.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.xmpp.log_output._LogOutputDecorator.warning

- Kind: method
- Signature: (self, area, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "area", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/xmpp/log_output.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.xmpp.log_output.g_logOutput

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

### messenger.proto.xmpp.log_output.viewitems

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

### messenger.proto.xmpp.log_output.viewvalues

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
    "first_line": 296, 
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

- messenger.proto.xmpp.log_output.CLIENT_LOG_AREA — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.log_output.ConsoleLogOutput — DECLARES_METHOD → messenger.proto.xmpp.log_output.ConsoleLogOutput._ConsoleLogOutput__makeHeader (Runtime class dictionary)
- messenger.proto.xmpp.log_output.ConsoleLogOutput — DECLARES_METHOD → messenger.proto.xmpp.log_output.ConsoleLogOutput.debug (Runtime class dictionary)
- messenger.proto.xmpp.log_output.ConsoleLogOutput — DECLARES_METHOD → messenger.proto.xmpp.log_output.ConsoleLogOutput.error (Runtime class dictionary)
- messenger.proto.xmpp.log_output.ConsoleLogOutput — DECLARES_METHOD → messenger.proto.xmpp.log_output.ConsoleLogOutput.warning (Runtime class dictionary)
- messenger.proto.xmpp.log_output.ConsoleLogOutput — INHERITS → messenger.proto.xmpp.log_output.ILogOutput (Runtime class __bases__)
- messenger.proto.xmpp.log_output.ILogOutput — DECLARES_METHOD → messenger.proto.xmpp.log_output.ILogOutput.clear (Runtime class dictionary)
- messenger.proto.xmpp.log_output.ILogOutput — DECLARES_METHOD → messenger.proto.xmpp.log_output.ILogOutput.debug (Runtime class dictionary)
- messenger.proto.xmpp.log_output.ILogOutput — DECLARES_METHOD → messenger.proto.xmpp.log_output.ILogOutput.error (Runtime class dictionary)
- messenger.proto.xmpp.log_output.ILogOutput — DECLARES_METHOD → messenger.proto.xmpp.log_output.ILogOutput.warning (Runtime class dictionary)
- messenger.proto.xmpp.log_output.ILogOutput — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.log_output._LogOutputDecorator — DECLARES_METHOD → messenger.proto.xmpp.log_output._LogOutputDecorator.addOutput (Runtime class dictionary)
- messenger.proto.xmpp.log_output._LogOutputDecorator — DECLARES_METHOD → messenger.proto.xmpp.log_output._LogOutputDecorator.clear (Runtime class dictionary)
- messenger.proto.xmpp.log_output._LogOutputDecorator — DECLARES_METHOD → messenger.proto.xmpp.log_output._LogOutputDecorator.debug (Runtime class dictionary)
- messenger.proto.xmpp.log_output._LogOutputDecorator — DECLARES_METHOD → messenger.proto.xmpp.log_output._LogOutputDecorator.error (Runtime class dictionary)
- messenger.proto.xmpp.log_output._LogOutputDecorator — DECLARES_METHOD → messenger.proto.xmpp.log_output._LogOutputDecorator.getOutput (Runtime class dictionary)
- messenger.proto.xmpp.log_output._LogOutputDecorator — DECLARES_METHOD → messenger.proto.xmpp.log_output._LogOutputDecorator.removeOutput (Runtime class dictionary)
- messenger.proto.xmpp.log_output._LogOutputDecorator — DECLARES_METHOD → messenger.proto.xmpp.log_output._LogOutputDecorator.warning (Runtime class dictionary)
- messenger.proto.xmpp.log_output._LogOutputDecorator — INHERITS → messenger.proto.xmpp.log_output.ILogOutput (Runtime class __bases__)
- messenger.proto.xmpp.log_output — EXPOSES_RUNTIME_INSTANCE → messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:34Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 20 relationships.
