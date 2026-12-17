# gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item runtime API

- Module: gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:19Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ModeSelectorLegacyItem", 
    "R", 
    "StrongholdsModeSelectorItem", 
    "backport", 
    "g_clanCache", 
    "g_clientUpdateManager"
  ]
}

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.modeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem"
}

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_StrongholdsModeSelectorItem__clanInfoUpdateHandler", 
    "_StrongholdsModeSelectorItem__resolveClanText", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onDisposing", 
    "_onInitializing"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__clanInfoUpdateHandler

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/strongholds_mode_selector_item.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__resolveClanText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/strongholds_mode_selector_item.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/strongholds_mode_selector_item.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/strongholds_mode_selector_item.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.g_clanCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

### gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.ModeSelectorLegacyItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__clanInfoUpdateHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._StrongholdsModeSelectorItem__resolveClanText (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem — DECLARES_METHOD → gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item.StrongholdsModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item — EXPOSES_RUNTIME_INSTANCE → gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.impl.lobby.mode_selector.items.strongholds_mode_selector_item — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:19Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 16 relationships.
