# messenger.proto.shared_messages runtime API

- Module: messenger.proto.shared_messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:07:02Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### messenger.proto.shared_messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "ClientActionMessage", 
    "ClientActionTemplateMessage", 
    "IChatMessage", 
    "absolute_import"
  ]
}

### messenger.proto.shared_messages.ACTION_MESSAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.shared_messages.ClientActionMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getMessage", 
    "getType", 
    "setMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

### messenger.proto.shared_messages.ClientActionMessage.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_messages.ClientActionMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.shared_messages.ClientActionMessage.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_messages.ClientActionMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.shared_messages.ClientActionMessage.setMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_messages.ClientActionMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.shared_messages.ClientActionTemplateMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getTemplateKey"
  ], 
  "bases": [
    "messenger.proto.shared_messages.ClientActionMessage"
  ]
}

### messenger.proto.shared_messages.ClientActionTemplateMessage.getTemplateKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_messages.ClientActionTemplateMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.shared_messages.IChatMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.shared_messages.IChatMessage.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.shared_messages.IChatMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 287, 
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

- messenger.proto.shared_messages.ACTION_MESSAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.shared_messages.ClientActionMessage — DECLARES_METHOD → messenger.proto.shared_messages.ClientActionMessage.getMessage (Runtime class dictionary)
- messenger.proto.shared_messages.ClientActionMessage — DECLARES_METHOD → messenger.proto.shared_messages.ClientActionMessage.getType (Runtime class dictionary)
- messenger.proto.shared_messages.ClientActionMessage — DECLARES_METHOD → messenger.proto.shared_messages.ClientActionMessage.setMessage (Runtime class dictionary)
- messenger.proto.shared_messages.ClientActionMessage — INHERITS → messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- messenger.proto.shared_messages.ClientActionTemplateMessage — DECLARES_METHOD → messenger.proto.shared_messages.ClientActionTemplateMessage.getTemplateKey (Runtime class dictionary)
- messenger.proto.shared_messages.ClientActionTemplateMessage — INHERITS → messenger.proto.shared_messages.ClientActionMessage (Runtime class __bases__)
- messenger.proto.shared_messages.IChatMessage — DECLARES_METHOD → messenger.proto.shared_messages.IChatMessage.getMessage (Runtime class dictionary)
- messenger.proto.shared_messages.IChatMessage — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:07:02Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
