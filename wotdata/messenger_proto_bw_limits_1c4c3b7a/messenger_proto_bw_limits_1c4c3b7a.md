# messenger.proto.bw.limits runtime API

- Module: messenger.proto.bw.limits
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:22Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### messenger.proto.bw.limits

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "attribute_count": 5, 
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
  "owner_class": "messenger.proto.bw.limits.BattleLimits"
}

### messenger.proto.bw.limits.BattleLimits.getHistoryMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.limits.BattleLimits"
}

### messenger.proto.bw.limits.BattleLimits.getMessageMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.limits.BattleLimits"
}

### messenger.proto.bw.limits.CHANNEL_LIMIT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 7, 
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
  "owner_class": "messenger.proto.bw.limits.IProtoLimits"
}

### messenger.proto.bw.limits.IProtoLimits.getHistoryMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.limits.IProtoLimits"
}

### messenger.proto.bw.limits.IProtoLimits.getMessageMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.limits.IProtoLimits"
}

### messenger.proto.bw.limits.LobbyLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "messenger.proto.bw.limits.LobbyLimits"
}

### messenger.proto.bw.limits.LobbyLimits.getHistoryMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.limits.LobbyLimits"
}

### messenger.proto.bw.limits.LobbyLimits.getMessageMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw.limits.LobbyLimits"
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
  "attribute_count": 3, 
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

- 2026-12-13T12:34:22Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 14 relationships.
