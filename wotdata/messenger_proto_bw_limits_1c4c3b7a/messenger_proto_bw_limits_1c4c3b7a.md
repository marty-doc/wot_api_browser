# messenger.proto.bw.limits runtime API

- Module: messenger.proto.bw.limits
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:27Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### messenger.proto.bw.limits

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BattleLimits", 
    "CHANNEL_LIMIT", 
    "CHAT_MESSAGE_MAX_LENGTH", 
    "CHAT_MESSAGE_MAX_LENGTH_IN_BATTLE", 
    "IProtoLimits", 
    "LobbyLimits", 
    "MESSAGES_HISTORY_MAX_LEN", 
    "SoftException", 
    "absolute_import"
  ]
}

### messenger.proto.bw.limits.BattleLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBroadcastCoolDown", 
    "getHistoryMaxLength", 
    "getMessageMaxLength"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoLimits"
  ]
}

### messenger.proto.bw.limits.BattleLimits.getBroadcastCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.limits.BattleLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/limits.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.limits.BattleLimits.getHistoryMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.limits.BattleLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/limits.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.limits.BattleLimits.getMessageMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.limits.BattleLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/limits.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.limits.CHANNEL_LIMIT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "NAME_MAX_LENGTH", 
    "NAME_MIN_LENGTH", 
    "PWD_MAX_LENGTH", 
    "PWD_MIN_LENGTH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.limits.CHAT_MESSAGE_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw.limits.CHAT_MESSAGE_MAX_LENGTH_IN_BATTLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw.limits.IProtoLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBroadcastCoolDown", 
    "getHistoryMaxLength", 
    "getMessageMaxLength"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw.limits.IProtoLimits.getBroadcastCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.limits.IProtoLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.limits.IProtoLimits.getHistoryMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.limits.IProtoLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.limits.IProtoLimits.getMessageMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.limits.IProtoLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.limits.LobbyLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getBroadcastCoolDown", 
    "getHistoryMaxLength", 
    "getMessageMaxLength"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoLimits"
  ]
}

### messenger.proto.bw.limits.LobbyLimits.getBroadcastCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.limits.LobbyLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/limits.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.limits.LobbyLimits.getHistoryMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.limits.LobbyLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/limits.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.limits.LobbyLimits.getMessageMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.limits.LobbyLimits", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw/limits.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw.limits.MESSAGES_HISTORY_MAX_LEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw.limits.SoftException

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.bw.limits.BattleLimits — DECLARES_METHOD → messenger.proto.bw.limits.BattleLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.bw.limits.BattleLimits — DECLARES_METHOD → messenger.proto.bw.limits.BattleLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.bw.limits.BattleLimits — DECLARES_METHOD → messenger.proto.bw.limits.BattleLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.bw.limits.BattleLimits — INHERITS → messenger.proto.interfaces.IProtoLimits (Runtime class __bases__)
- messenger.proto.bw.limits.CHANNEL_LIMIT — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.limits.IProtoLimits — DECLARES_METHOD → messenger.proto.bw.limits.IProtoLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.bw.limits.IProtoLimits — DECLARES_METHOD → messenger.proto.bw.limits.IProtoLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.bw.limits.IProtoLimits — DECLARES_METHOD → messenger.proto.bw.limits.IProtoLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.bw.limits.IProtoLimits — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.limits.LobbyLimits — DECLARES_METHOD → messenger.proto.bw.limits.LobbyLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.bw.limits.LobbyLimits — DECLARES_METHOD → messenger.proto.bw.limits.LobbyLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.bw.limits.LobbyLimits — DECLARES_METHOD → messenger.proto.bw.limits.LobbyLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.bw.limits.LobbyLimits — INHERITS → messenger.proto.interfaces.IProtoLimits (Runtime class __bases__)
- messenger.proto.bw.limits.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:27Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 14 relationships.
