# gui.shared.utils.requesters.game_restrictions_requester runtime API

- Module: gui.shared.utils.requesters.game_restrictions_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:31Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.game_restrictions_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "GameRestrictionsRequester", 
    "IGameRestrictionsRequester", 
    "RESTRICTION_KEY", 
    "absolute_import", 
    "typing"
  ]
}

### gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_requestCache", 
    "getKickAt", 
    "hasSessionLimit", 
    "privateChat", 
    "session", 
    "settings"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IGameRestrictionsRequester"
  ]
}

### gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/game_restrictions_requester.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.getKickAt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/game_restrictions_requester.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.hasSessionLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester"
}

### gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.privateChat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester"
}

### gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.session

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester"
}

### gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester"
}

### gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getKickAt", 
    "hasSessionLimit", 
    "privateChat", 
    "session", 
    "settings"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.getKickAt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.hasSessionLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester"
}

### gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.privateChat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester"
}

### gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.session

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester"
}

### gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester"
}

### gui.shared.utils.requesters.game_restrictions_requester.RESTRICTION_KEY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "PAYMENT", 
    "PRIVATE_CHAT", 
    "PUBLIC_CHAT", 
    "SESSION", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.game_restrictions_requester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester — DECLARES_METHOD → gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester — DECLARES_METHOD → gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.getKickAt (Runtime class dictionary)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.hasSessionLimit (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.privateChat (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.session (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester.settings (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.game_restrictions_requester.GameRestrictionsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IGameRestrictionsRequester (Runtime class __bases__)
- gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester — DECLARES_METHOD → gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.getKickAt (Runtime class dictionary)
- gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.hasSessionLimit (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.privateChat (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.session (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester.settings (Runtime property descriptor)
- gui.shared.utils.requesters.game_restrictions_requester.IGameRestrictionsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.game_restrictions_requester.RESTRICTION_KEY — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.game_restrictions_requester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.game_restrictions_requester — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:31Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 22 relationships.
