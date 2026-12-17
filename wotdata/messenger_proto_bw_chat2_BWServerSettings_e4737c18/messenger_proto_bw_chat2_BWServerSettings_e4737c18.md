# messenger.proto.bw_chat2.BWServerSettings runtime API

- Module: messenger.proto.bw_chat2.BWServerSettings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:34Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2.BWServerSettings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BWServerSettings", 
    "IProtoSettings", 
    "absolute_import"
  ]
}

### messenger.proto.bw_chat2.BWServerSettings.BWServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isEnabled"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoSettings"
  ]
}

### messenger.proto.bw_chat2.BWServerSettings.BWServerSettings.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWServerSettings.BWServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/BWServerSettings.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWServerSettings.IProtoSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "isEnabled", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.BWServerSettings.IProtoSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWServerSettings.IProtoSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWServerSettings.IProtoSettings.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWServerSettings.IProtoSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.BWServerSettings.IProtoSettings.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.BWServerSettings.IProtoSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.bw_chat2.BWServerSettings.BWServerSettings — DECLARES_METHOD → messenger.proto.bw_chat2.BWServerSettings.BWServerSettings.isEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.BWServerSettings.BWServerSettings — INHERITS → messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)
- messenger.proto.bw_chat2.BWServerSettings.IProtoSettings — DECLARES_METHOD → messenger.proto.bw_chat2.BWServerSettings.IProtoSettings.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.BWServerSettings.IProtoSettings — DECLARES_METHOD → messenger.proto.bw_chat2.BWServerSettings.IProtoSettings.isEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.BWServerSettings.IProtoSettings — DECLARES_METHOD → messenger.proto.bw_chat2.BWServerSettings.IProtoSettings.update (Runtime class dictionary)
- messenger.proto.bw_chat2.BWServerSettings.IProtoSettings — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:34Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
