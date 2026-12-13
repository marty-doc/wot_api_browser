# avatar_helpers.AvatarSyncData runtime API

- Module: avatar_helpers.AvatarSyncData
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:34Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### avatar_helpers.AvatarSyncData

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AccountCommands", 
    "AvatarSyncData", 
    "absolute_import"
  ]
}

### avatar_helpers.AvatarSyncData.AvatarSyncData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AvatarSyncData__onSyncResponse", 
    "onAvatarBecomeNonPlayer", 
    "onAvatarBecomePlayer", 
    "setAvatar", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_helpers.AvatarSyncData.AvatarSyncData._AvatarSyncData__onSyncResponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_helpers.AvatarSyncData.AvatarSyncData"
}

### avatar_helpers.AvatarSyncData.AvatarSyncData.onAvatarBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_helpers.AvatarSyncData.AvatarSyncData"
}

### avatar_helpers.AvatarSyncData.AvatarSyncData.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_helpers.AvatarSyncData.AvatarSyncData"
}

### avatar_helpers.AvatarSyncData.AvatarSyncData.setAvatar

- Kind: method
- Signature: (self, avatar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_helpers.AvatarSyncData.AvatarSyncData"
}

### avatar_helpers.AvatarSyncData.AvatarSyncData.waitForSync

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_helpers.AvatarSyncData.AvatarSyncData"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- avatar_helpers.AvatarSyncData.AvatarSyncData — DECLARES_METHOD → avatar_helpers.AvatarSyncData.AvatarSyncData._AvatarSyncData__onSyncResponse (Runtime class dictionary)
- avatar_helpers.AvatarSyncData.AvatarSyncData — DECLARES_METHOD → avatar_helpers.AvatarSyncData.AvatarSyncData.onAvatarBecomeNonPlayer (Runtime class dictionary)
- avatar_helpers.AvatarSyncData.AvatarSyncData — DECLARES_METHOD → avatar_helpers.AvatarSyncData.AvatarSyncData.onAvatarBecomePlayer (Runtime class dictionary)
- avatar_helpers.AvatarSyncData.AvatarSyncData — DECLARES_METHOD → avatar_helpers.AvatarSyncData.AvatarSyncData.setAvatar (Runtime class dictionary)
- avatar_helpers.AvatarSyncData.AvatarSyncData — DECLARES_METHOD → avatar_helpers.AvatarSyncData.AvatarSyncData.waitForSync (Runtime class dictionary)
- avatar_helpers.AvatarSyncData.AvatarSyncData — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_helpers.AvatarSyncData — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:34Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
