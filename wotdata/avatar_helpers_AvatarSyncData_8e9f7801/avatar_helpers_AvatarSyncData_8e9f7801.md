# avatar_helpers.AvatarSyncData runtime API

- Module: avatar_helpers.AvatarSyncData
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:47Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### avatar_helpers.AvatarSyncData

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "attribute_count": 5, 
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
  "owner_class": "avatar_helpers.AvatarSyncData.AvatarSyncData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncID", 
      "resultID", 
      "ext"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/avatar_helpers/AvatarSyncData.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_helpers.AvatarSyncData.AvatarSyncData.onAvatarBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_helpers.AvatarSyncData.AvatarSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_helpers/AvatarSyncData.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_helpers.AvatarSyncData.AvatarSyncData.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_helpers.AvatarSyncData.AvatarSyncData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_helpers/AvatarSyncData.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_helpers.AvatarSyncData.AvatarSyncData.setAvatar

- Kind: method
- Signature: (self, avatar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_helpers.AvatarSyncData.AvatarSyncData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_helpers/AvatarSyncData.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_helpers.AvatarSyncData.AvatarSyncData.waitForSync

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_helpers.AvatarSyncData.AvatarSyncData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_helpers/AvatarSyncData.py", 
    "first_line": 36, 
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

- avatar_helpers.AvatarSyncData.AvatarSyncData — DECLARES_METHOD → avatar_helpers.AvatarSyncData.AvatarSyncData._AvatarSyncData__onSyncResponse (Runtime class dictionary)
- avatar_helpers.AvatarSyncData.AvatarSyncData — DECLARES_METHOD → avatar_helpers.AvatarSyncData.AvatarSyncData.onAvatarBecomeNonPlayer (Runtime class dictionary)
- avatar_helpers.AvatarSyncData.AvatarSyncData — DECLARES_METHOD → avatar_helpers.AvatarSyncData.AvatarSyncData.onAvatarBecomePlayer (Runtime class dictionary)
- avatar_helpers.AvatarSyncData.AvatarSyncData — DECLARES_METHOD → avatar_helpers.AvatarSyncData.AvatarSyncData.setAvatar (Runtime class dictionary)
- avatar_helpers.AvatarSyncData.AvatarSyncData — DECLARES_METHOD → avatar_helpers.AvatarSyncData.AvatarSyncData.waitForSync (Runtime class dictionary)
- avatar_helpers.AvatarSyncData.AvatarSyncData — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_helpers.AvatarSyncData — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:47Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
