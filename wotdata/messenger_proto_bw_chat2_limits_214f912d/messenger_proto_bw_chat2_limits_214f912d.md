# messenger.proto.bw_chat2.limits runtime API

- Module: messenger.proto.bw_chat2.limits
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:24Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2.limits

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ArenaLimits", 
    "FindUserLimits", 
    "IProtoLimits", 
    "MESSENGER_LIMITS", 
    "SoftException", 
    "UnitLimits", 
    "absolute_import"
  ]
}

### messenger.proto.bw_chat2.limits.ArenaLimits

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

### messenger.proto.bw_chat2.limits.ArenaLimits.getBroadcastCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.limits.ArenaLimits"
}

### messenger.proto.bw_chat2.limits.ArenaLimits.getHistoryMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.limits.ArenaLimits"
}

### messenger.proto.bw_chat2.limits.ArenaLimits.getMessageMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.limits.ArenaLimits"
}

### messenger.proto.bw_chat2.limits.FindUserLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getBroadcastCoolDown", 
    "getHistoryMaxLength", 
    "getMaxResultSize", 
    "getMessageMaxLength", 
    "getRequestCooldown"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoLimits"
  ]
}

### messenger.proto.bw_chat2.limits.FindUserLimits.getBroadcastCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.limits.FindUserLimits"
}

### messenger.proto.bw_chat2.limits.FindUserLimits.getHistoryMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.limits.FindUserLimits"
}

### messenger.proto.bw_chat2.limits.FindUserLimits.getMaxResultSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.limits.FindUserLimits"
}

### messenger.proto.bw_chat2.limits.FindUserLimits.getMessageMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.limits.FindUserLimits"
}

### messenger.proto.bw_chat2.limits.FindUserLimits.getRequestCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.limits.FindUserLimits"
}

### messenger.proto.bw_chat2.limits.IProtoLimits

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

### messenger.proto.bw_chat2.limits.IProtoLimits.getBroadcastCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.limits.IProtoLimits"
}

### messenger.proto.bw_chat2.limits.IProtoLimits.getHistoryMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.limits.IProtoLimits"
}

### messenger.proto.bw_chat2.limits.IProtoLimits.getMessageMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.limits.IProtoLimits"
}

### messenger.proto.bw_chat2.limits.MESSENGER_LIMITS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ADMIN_COMMANDS_FROM_CLIENT_COOLDOWN_SEC", 
    "BATTLE_CHANNEL_MESSAGE_MAX_SIZE", 
    "BATTLE_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "BROADCASTS_FROM_CLIENT_COOLDOWN_SEC", 
    "FIND_USERS_BY_NAME_MAX_RESULT_SIZE", 
    "FIND_USERS_BY_NAME_REQUEST_COOLDOWN_SEC", 
    "UNIT_CHANNEL_MESSAGE_MAX_SIZE", 
    "UNIT_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "VOIP_CREDENTIALS_REQUEST_COOLDOWN_SEC"
  ], 
  "bases": []
}

### messenger.proto.bw_chat2.limits.SoftException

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

### messenger.proto.bw_chat2.limits.UnitLimits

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

### messenger.proto.bw_chat2.limits.UnitLimits.getBroadcastCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.limits.UnitLimits"
}

### messenger.proto.bw_chat2.limits.UnitLimits.getHistoryMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.limits.UnitLimits"
}

### messenger.proto.bw_chat2.limits.UnitLimits.getMessageMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.limits.UnitLimits"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.bw_chat2.limits.ArenaLimits — DECLARES_METHOD → messenger.proto.bw_chat2.limits.ArenaLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.ArenaLimits — DECLARES_METHOD → messenger.proto.bw_chat2.limits.ArenaLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.ArenaLimits — DECLARES_METHOD → messenger.proto.bw_chat2.limits.ArenaLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.ArenaLimits — INHERITS → messenger.proto.interfaces.IProtoLimits (Runtime class __bases__)
- messenger.proto.bw_chat2.limits.FindUserLimits — DECLARES_METHOD → messenger.proto.bw_chat2.limits.FindUserLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.FindUserLimits — DECLARES_METHOD → messenger.proto.bw_chat2.limits.FindUserLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.FindUserLimits — DECLARES_METHOD → messenger.proto.bw_chat2.limits.FindUserLimits.getMaxResultSize (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.FindUserLimits — DECLARES_METHOD → messenger.proto.bw_chat2.limits.FindUserLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.FindUserLimits — DECLARES_METHOD → messenger.proto.bw_chat2.limits.FindUserLimits.getRequestCooldown (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.FindUserLimits — INHERITS → messenger.proto.interfaces.IProtoLimits (Runtime class __bases__)
- messenger.proto.bw_chat2.limits.IProtoLimits — DECLARES_METHOD → messenger.proto.bw_chat2.limits.IProtoLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.IProtoLimits — DECLARES_METHOD → messenger.proto.bw_chat2.limits.IProtoLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.IProtoLimits — DECLARES_METHOD → messenger.proto.bw_chat2.limits.IProtoLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.IProtoLimits — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.limits.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- messenger.proto.bw_chat2.limits.UnitLimits — DECLARES_METHOD → messenger.proto.bw_chat2.limits.UnitLimits.getBroadcastCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.UnitLimits — DECLARES_METHOD → messenger.proto.bw_chat2.limits.UnitLimits.getHistoryMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.UnitLimits — DECLARES_METHOD → messenger.proto.bw_chat2.limits.UnitLimits.getMessageMaxLength (Runtime class dictionary)
- messenger.proto.bw_chat2.limits.UnitLimits — INHERITS → messenger.proto.interfaces.IProtoLimits (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:24Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 19 relationships.
