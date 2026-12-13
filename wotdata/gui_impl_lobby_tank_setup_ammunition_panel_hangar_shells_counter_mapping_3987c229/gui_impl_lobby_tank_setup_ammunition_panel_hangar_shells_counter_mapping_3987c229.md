# gui.impl.lobby.tank_setup.ammunition_panel.hangar_shells_counter_mapping runtime API

- Module: gui.impl.lobby.tank_setup.ammunition_panel.hangar_shells_counter_mapping
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:02:22Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_shells_counter_mapping

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ShellCounterMapping", 
    "UI_STORAGE_KEYS"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_shells_counter_mapping.ShellCounterMapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_shells_counter_mapping.UI_STORAGE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACHIEVEMENT_EDIT_VIEW_VISITED", 
    "AUTO_RELOAD_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOOT_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOT_NPD_SHELLS_MARK_IS_SHOWN", 
    "C11N_VEHICLE_LIST_HINT_ACTION_TAKEN", 
    "DISABLE_ANIMATED_TOOLTIP", 
    "DUAL_ACCURACY_HIGHLIGHTS_COUNTER", 
    "DUAL_GUN_HIGHLIGHTS_COUNTER", 
    "FIELD_POST_HINT_IS_SHOWN", 
    "IS_CONFIRM_EMAIL_OVERLAY_ALLOWED", 
    "LIMITED_UI_ALL_NOVICE_RULES_COMPLETED", 
    "MUTABLE_DAMAGE_SHELL_MARK_IS_SHOWN", 
    "NEW_C11N_SECTION_HINT_ACTION_TAKEN", 
    "ONE_TIME_GIFT_INTRO_SHOWN", 
    "OPTIONAL_DEVICE_SETUP_INTRO_SHOWN", 
    "POST_PROGRESSION_INTRO_SHOWN", 
    "REFERRAL_BUTTON_CIRCLES_SHOWN", 
    "ROCKET_ACCELERATION_HIGHLIGHTS_COUNTER", 
    "STEAM_ADD_EMAIL_OVERLAY_SHOWN", 
    "TURBOSHAFT_HIGHLIGHTS_COUNTER", 
    "TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "VEHICLE_C11N_FILTER_HINT_ACTION_TAKEN", 
    "VEH_PREVIEW_POST_PROGRESSION_BULLET_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.ammunition_panel.hangar_shells_counter_mapping.ShellCounterMapping — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_shells_counter_mapping.UI_STORAGE_KEYS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:02:22Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
