# account_helpers.abilities runtime API

- Module: account_helpers.abilities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:01Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### account_helpers.abilities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AbilitiesHelper", 
    "AbilitiesManager", 
    "AccountCommands", 
    "absolute_import", 
    "range"
  ]
}

### account_helpers.abilities.AbilitiesHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "abilitiesManager", 
    "addPerks", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetPerks", 
    "setAccount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.abilities.AbilitiesHelper.abilitiesManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.abilities.AbilitiesHelper"
}

### account_helpers.abilities.AbilitiesHelper.addPerks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.AbilitiesHelper"
}

### account_helpers.abilities.AbilitiesHelper.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.AbilitiesHelper"
}

### account_helpers.abilities.AbilitiesHelper.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.AbilitiesHelper"
}

### account_helpers.abilities.AbilitiesHelper.resetPerks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.AbilitiesHelper"
}

### account_helpers.abilities.AbilitiesHelper.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.AbilitiesHelper"
}

### account_helpers.abilities.AbilitiesManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFAULT_PRIORITY", 
    "addBuild", 
    "destroy", 
    "getPerkLevelByVehicle", 
    "getPerksByVehicle", 
    "getPerksListByVehicle", 
    "getScopesNames", 
    "modifyBuild", 
    "removePerksByVehicle", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.abilities.AbilitiesManager.addBuild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

### account_helpers.abilities.AbilitiesManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

### account_helpers.abilities.AbilitiesManager.getPerkLevelByVehicle

- Kind: method
- Signature: (self, vehInvID, scopeName, perkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

### account_helpers.abilities.AbilitiesManager.getPerksByVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

### account_helpers.abilities.AbilitiesManager.getPerksListByVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

### account_helpers.abilities.AbilitiesManager.getScopesNames

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

### account_helpers.abilities.AbilitiesManager.modifyBuild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

### account_helpers.abilities.AbilitiesManager.removePerksByVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

### account_helpers.abilities.AbilitiesManager.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.AbilitiesManager"
}

### account_helpers.abilities.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### account_helpers.abilities.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.range"
}

### account_helpers.abilities.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.range"
}

### account_helpers.abilities.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.abilities.range"
}

### account_helpers.abilities.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.abilities.range"
}

### account_helpers.abilities.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.abilities.range"
}

### account_helpers.abilities.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.abilities.range"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.abilities.AbilitiesHelper — DECLARES_METHOD → account_helpers.abilities.AbilitiesHelper.addPerks (Runtime class dictionary)
- account_helpers.abilities.AbilitiesHelper — DECLARES_METHOD → account_helpers.abilities.AbilitiesHelper.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.abilities.AbilitiesHelper — DECLARES_METHOD → account_helpers.abilities.AbilitiesHelper.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.abilities.AbilitiesHelper — DECLARES_METHOD → account_helpers.abilities.AbilitiesHelper.resetPerks (Runtime class dictionary)
- account_helpers.abilities.AbilitiesHelper — DECLARES_METHOD → account_helpers.abilities.AbilitiesHelper.setAccount (Runtime class dictionary)
- account_helpers.abilities.AbilitiesHelper — DECLARES_PROPERTY → account_helpers.abilities.AbilitiesHelper.abilitiesManager (Runtime property descriptor)
- account_helpers.abilities.AbilitiesHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.abilities.AbilitiesManager — DECLARES_METHOD → account_helpers.abilities.AbilitiesManager.addBuild (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager — DECLARES_METHOD → account_helpers.abilities.AbilitiesManager.destroy (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager — DECLARES_METHOD → account_helpers.abilities.AbilitiesManager.getPerkLevelByVehicle (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager — DECLARES_METHOD → account_helpers.abilities.AbilitiesManager.getPerksByVehicle (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager — DECLARES_METHOD → account_helpers.abilities.AbilitiesManager.getPerksListByVehicle (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager — DECLARES_METHOD → account_helpers.abilities.AbilitiesManager.getScopesNames (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager — DECLARES_METHOD → account_helpers.abilities.AbilitiesManager.modifyBuild (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager — DECLARES_METHOD → account_helpers.abilities.AbilitiesManager.removePerksByVehicle (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager — DECLARES_METHOD → account_helpers.abilities.AbilitiesManager.reset (Runtime class dictionary)
- account_helpers.abilities.AbilitiesManager — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.abilities.range — DECLARES_METHOD → account_helpers.abilities.range._newrange__getitem_slice (Runtime class dictionary)
- account_helpers.abilities.range — DECLARES_METHOD → account_helpers.abilities.range.count (Runtime class dictionary)
- account_helpers.abilities.range — DECLARES_METHOD → account_helpers.abilities.range.index (Runtime class dictionary)
- account_helpers.abilities.range — DECLARES_PROPERTY → account_helpers.abilities.range.start (Runtime property descriptor)
- account_helpers.abilities.range — DECLARES_PROPERTY → account_helpers.abilities.range.step (Runtime property descriptor)
- account_helpers.abilities.range — DECLARES_PROPERTY → account_helpers.abilities.range.stop (Runtime property descriptor)
- account_helpers.abilities.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- account_helpers.abilities — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:01Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 25 relationships.
