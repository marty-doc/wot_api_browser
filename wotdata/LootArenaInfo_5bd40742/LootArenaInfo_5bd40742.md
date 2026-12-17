# LootArenaInfo runtime API

- Module: LootArenaInfo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:41Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### LootArenaInfo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AirDropEvent", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "LootArenaInfo", 
    "_getNewValue", 
    "absolute_import", 
    "g_eventBus"
  ]
}

### LootArenaInfo.AirDropEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AIR_DROP_ENTERED", 
    "AIR_DROP_LANDED", 
    "AIR_DROP_LEFT", 
    "AIR_DROP_NXT_SPAWNED", 
    "AIR_DROP_SPAWNED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### LootArenaInfo.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LootArenaInfo.LootArenaInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "setSlice_lootPositions", 
    "set_lootPositions"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### LootArenaInfo.LootArenaInfo.setSlice_lootPositions

- Kind: method
- Signature: (self, path, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LootArenaInfo.LootArenaInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "oldValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/LootArenaInfo.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LootArenaInfo.LootArenaInfo.set_lootPositions

- Kind: method
- Signature: (self, prevLootPositions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LootArenaInfo.LootArenaInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevLootPositions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/LootArenaInfo.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LootArenaInfo._getNewValue

- Kind: function
- Signature: (sequence, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/LootArenaInfo.py", 
    "first_line": 35, 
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

- LootArenaInfo.AirDropEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- LootArenaInfo.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- LootArenaInfo.LootArenaInfo — DECLARES_METHOD → LootArenaInfo.LootArenaInfo.setSlice_lootPositions (Runtime class dictionary)
- LootArenaInfo.LootArenaInfo — DECLARES_METHOD → LootArenaInfo.LootArenaInfo.set_lootPositions (Runtime class dictionary)
- LootArenaInfo.LootArenaInfo — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LootArenaInfo — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:41Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
