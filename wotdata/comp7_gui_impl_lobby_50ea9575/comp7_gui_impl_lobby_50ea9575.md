# comp7.gui.impl.lobby runtime API

- Module: comp7.gui.impl.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:56:24Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_fightButtonTooltipGetter", 
    "absolute_import", 
    "alert_message_presenter", 
    "battle_results", 
    "comp7_event_banner", 
    "comp7_helpers", 
    "comp7_intro_screen", 
    "comp7_no_vehicles_screen", 
    "entry_point_presenter", 
    "hangar", 
    "meta_view", 
    "missions", 
    "mode_selector", 
    "page", 
    "platoon", 
    "registerComp7Lobby", 
    "rewards_screen", 
    "rewards_selection_screen", 
    "role_skill_slot_presenter", 
    "schedule_presenter", 
    "season_modifier_presenter", 
    "tank_setup", 
    "tooltips", 
    "tournaments", 
    "user_missions", 
    "user_missions_presenter", 
    "weekly_quests_widget_presenter"
  ]
}

### comp7.gui.impl.lobby._fightButtonTooltipGetter

- Kind: function
- Signature: (pValidation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pValidation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/__init__.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.registerComp7Lobby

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
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/__init__.py", 
    "first_line": 5, 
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

- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.alert_message_presenter (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.battle_results (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.comp7_event_banner (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.comp7_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.comp7_intro_screen (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.comp7_no_vehicles_screen (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.entry_point_presenter (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.hangar (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.meta_view (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.missions (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.mode_selector (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.page (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.platoon (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.rewards_screen (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.rewards_selection_screen (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.role_skill_slot_presenter (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.schedule_presenter (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.season_modifier_presenter (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.tank_setup (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.tooltips (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.tournaments (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.user_missions (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.user_missions_presenter (Runtime module namespace reference)
- comp7.gui.impl.lobby — IMPORTS → comp7.gui.impl.lobby.weekly_quests_widget_presenter (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:56:24Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 24 relationships.
