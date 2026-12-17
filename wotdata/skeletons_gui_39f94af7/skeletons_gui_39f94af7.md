# skeletons.gui runtime API

- Module: skeletons.gui
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:21Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### skeletons.gui

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "INovelty", 
    "app_loader", 
    "battle_hints", 
    "battle_matters", 
    "battle_results", 
    "battle_session", 
    "challenges", 
    "customization", 
    "event_boards_controllers", 
    "game_control", 
    "game_window_controller", 
    "goodies", 
    "hangar_cameras", 
    "impl", 
    "lobby_context", 
    "login_manager", 
    "offers", 
    "pet_system", 
    "platform", 
    "prb_control", 
    "prebattle_hints", 
    "resource_well", 
    "server_events", 
    "shared", 
    "skill", 
    "sounds", 
    "storage_novelty", 
    "system_messages", 
    "techtree_events", 
    "turret_gun_angles", 
    "web"
  ]
}

### skeletons.gui.INovelty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "fini", 
    "init", 
    "noveltyCount", 
    "onUpdated", 
    "setAsSeen", 
    "showNovelty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.INovelty.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.INovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/__init__.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.INovelty.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.INovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/__init__.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.INovelty.noveltyCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.INovelty"
}

### skeletons.gui.INovelty.setAsSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.INovelty", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/__init__.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.INovelty.showNovelty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.INovelty"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.INovelty — DECLARES_METHOD → skeletons.gui.INovelty.fini (Runtime class dictionary)
- skeletons.gui.INovelty — DECLARES_METHOD → skeletons.gui.INovelty.init (Runtime class dictionary)
- skeletons.gui.INovelty — DECLARES_METHOD → skeletons.gui.INovelty.setAsSeen (Runtime class dictionary)
- skeletons.gui.INovelty — DECLARES_PROPERTY → skeletons.gui.INovelty.noveltyCount (Runtime property descriptor)
- skeletons.gui.INovelty — DECLARES_PROPERTY → skeletons.gui.INovelty.showNovelty (Runtime property descriptor)
- skeletons.gui.INovelty — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui — IMPORTS → skeletons.gui.app_loader (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.battle_hints (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.battle_matters (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.battle_results (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.battle_session (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.challenges (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.customization (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.event_boards_controllers (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.game_control (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.game_window_controller (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.goodies (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.hangar_cameras (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.impl (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.lobby_context (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.login_manager (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.offers (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.pet_system (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.platform (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.prb_control (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.prebattle_hints (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.resource_well (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.server_events (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.shared (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.skill (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.sounds (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.storage_novelty (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.system_messages (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.techtree_events (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.turret_gun_angles (Runtime module namespace reference)
- skeletons.gui — IMPORTS → skeletons.gui.web (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:21Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 36 relationships.
