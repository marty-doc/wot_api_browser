# messenger.proto.xmpp.log_output runtime API

- Module: messenger.proto.xmpp.log_output
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:33Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### messenger.proto.xmpp.log_output

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "attribute_count": 20, 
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
  "attribute_count": 6, 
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
  "owner_class": "messenger.proto.xmpp.log_output.ConsoleLogOutput"
}

### messenger.proto.xmpp.log_output.ConsoleLogOutput.debug

- Kind: method
- Signature: (self, area, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output.ConsoleLogOutput"
}

### messenger.proto.xmpp.log_output.ConsoleLogOutput.error

- Kind: method
- Signature: (self, area, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output.ConsoleLogOutput"
}

### messenger.proto.xmpp.log_output.ConsoleLogOutput.warning

- Kind: method
- Signature: (self, area, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output.ConsoleLogOutput"
}

### messenger.proto.xmpp.log_output.ILogOutput

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "messenger.proto.xmpp.log_output.ILogOutput"
}

### messenger.proto.xmpp.log_output.ILogOutput.debug

- Kind: method
- Signature: (self, area, message, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output.ILogOutput"
}

### messenger.proto.xmpp.log_output.ILogOutput.error

- Kind: method
- Signature: (self, area, message, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output.ILogOutput"
}

### messenger.proto.xmpp.log_output.ILogOutput.warning

- Kind: method
- Signature: (self, area, message, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output.ILogOutput"
}

### messenger.proto.xmpp.log_output.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.log_output.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.log_output.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.xmpp.log_output._LogOutputDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

### messenger.proto.xmpp.log_output._LogOutputDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

### messenger.proto.xmpp.log_output._LogOutputDecorator.debug

- Kind: method
- Signature: (self, area, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

### messenger.proto.xmpp.log_output._LogOutputDecorator.error

- Kind: method
- Signature: (self, area, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

### messenger.proto.xmpp.log_output._LogOutputDecorator.getOutput

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

### messenger.proto.xmpp.log_output._LogOutputDecorator.removeOutput

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

### messenger.proto.xmpp.log_output._LogOutputDecorator.warning

- Kind: method
- Signature: (self, area, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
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
  "callable": true
}

### messenger.proto.xmpp.log_output.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:34:33Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 20 relationships.
