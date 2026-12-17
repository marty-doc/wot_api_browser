# Loot runtime API

- Module: Loot
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:39Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### Loot

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "EVENT_BUS_SCOPE", 
    "Loot", 
    "LootEvent", 
    "Math", 
    "absolute_import", 
    "g_eventBus", 
    "loadLootById"
  ]
}

### Loot.EVENT_BUS_SCOPE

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

### Loot.Loot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld", 
    "set_pickedUpBy"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### Loot.Loot.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Loot.Loot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/Loot.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Loot.Loot.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Loot.Loot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/Loot.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Loot.Loot.set_pickedUpBy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Loot.Loot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/Loot.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Loot.LootEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "LOOT_PICKED_UP"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### Loot.loadLootById

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Loot.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- Loot.LootEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- Loot.Loot — DECLARES_METHOD → Loot.Loot.onEnterWorld (Runtime class dictionary)
- Loot.Loot — DECLARES_METHOD → Loot.Loot.onLeaveWorld (Runtime class dictionary)
- Loot.Loot — DECLARES_METHOD → Loot.Loot.set_pickedUpBy (Runtime class dictionary)
- Loot.Loot — INHERITS → BigWorld.Entity (Runtime class __bases__)
- Loot — IMPORTS → BigWorld (Runtime module namespace reference)
- Loot — IMPORTS → CGF (Runtime module namespace reference)
- Loot — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:39Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 9 relationships.
