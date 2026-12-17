# comp7_light.gui.impl.lobby runtime API

- Module: comp7_light.gui.impl.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:01Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "absolute_import", 
    "alert_message_presenter", 
    "battle_results", 
    "comp7_light_event_banner", 
    "comp7_light_helpers", 
    "comp7_light_intro_screen", 
    "comp7_light_no_vehicles_screen", 
    "entry_point_presenter", 
    "hangar", 
    "missions", 
    "mode_selector", 
    "page", 
    "platoon", 
    "progression_main_view", 
    "progression_quests_presenter", 
    "progression_view", 
    "registerComp7LightLobby", 
    "role_skill_slot_presenter", 
    "season_modifier_presenter", 
    "tooltips", 
    "user_missions", 
    "user_missions_presenter"
  ]
}

### comp7_light.gui.impl.lobby.registerComp7LightLobby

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
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/__init__.py", 
    "first_line": 4, 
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

- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.alert_message_presenter (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.battle_results (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.comp7_light_event_banner (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.comp7_light_helpers (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.comp7_light_intro_screen (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.entry_point_presenter (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.hangar (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.missions (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.mode_selector (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.page (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.platoon (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.progression_main_view (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.progression_quests_presenter (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.progression_view (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.role_skill_slot_presenter (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.season_modifier_presenter (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.tooltips (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.user_missions (Runtime module namespace reference)
- comp7_light.gui.impl.lobby — IMPORTS → comp7_light.gui.impl.lobby.user_missions_presenter (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:01Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 20 relationships.
