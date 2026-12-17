# battleground runtime API

- Module: battleground
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:35Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### battleground

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BorderVisual", 
    "absolute_import", 
    "airdrops", 
    "berserker_effect", 
    "bot_drop_object", 
    "component_loading", 
    "components", 
    "getKamikazeEquipmentDescr", 
    "iself_assembler", 
    "kill_cam_visuals", 
    "location_point_manager", 
    "loot_drop_object", 
    "loot_object", 
    "mines_object", 
    "simulated_scene", 
    "simulation_movement_tracker", 
    "vehicles"
  ]
}

### battleground.getKamikazeEquipmentDescr

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/__init__.py", 
    "first_line": 8, 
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

- battleground — IMPORTS → battleground.BorderVisual (Runtime module namespace reference)
- battleground — IMPORTS → battleground.airdrops (Runtime module namespace reference)
- battleground — IMPORTS → battleground.berserker_effect (Runtime module namespace reference)
- battleground — IMPORTS → battleground.bot_drop_object (Runtime module namespace reference)
- battleground — IMPORTS → battleground.component_loading (Runtime module namespace reference)
- battleground — IMPORTS → battleground.components (Runtime module namespace reference)
- battleground — IMPORTS → battleground.iself_assembler (Runtime module namespace reference)
- battleground — IMPORTS → battleground.kill_cam_visuals (Runtime module namespace reference)
- battleground — IMPORTS → battleground.location_point_manager (Runtime module namespace reference)
- battleground — IMPORTS → battleground.loot_drop_object (Runtime module namespace reference)
- battleground — IMPORTS → battleground.loot_object (Runtime module namespace reference)
- battleground — IMPORTS → battleground.mines_object (Runtime module namespace reference)
- battleground — IMPORTS → battleground.simulated_scene (Runtime module namespace reference)
- battleground — IMPORTS → battleground.simulation_movement_tracker (Runtime module namespace reference)
- battleground — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:35Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 15 relationships.
