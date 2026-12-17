# gui.battle_control.controllers.team_health_bar_ctrl runtime API

- Module: gui.battle_control.controllers.team_health_bar_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:37Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.team_health_bar_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "EVENT_BUS_SCOPE", 
    "ITeamHealthBarListener", 
    "TeamHealthBarController", 
    "ViewComponentsController", 
    "absolute_import", 
    "avatar_getter", 
    "division", 
    "events", 
    "g_eventBus", 
    "old_div", 
    "range", 
    "weakref"
  ]
}

### gui.battle_control.controllers.team_health_bar_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.team_health_bar_ctrl.EVENT_BUS_SCOPE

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

### gui.battle_control.controllers.team_health_bar_ctrl.ITeamHealthBarListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "updateTeamHealthPercent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.team_health_bar_ctrl.ITeamHealthBarListener.updateTeamHealthPercent

- Kind: method
- Signature: (self, allyPercentage, enemyPercentage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.ITeamHealthBarListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "allyPercentage", 
      "enemyPercentage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_health_bar_ctrl.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TeamHealthBarController__handleBattleLoading", 
    "_TeamHealthBarController__onTeamHealthPercentUpdate", 
    "_onBattleLoadingFinish", 
    "getControllerID", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController._TeamHealthBarController__handleBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_health_bar_ctrl.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController._TeamHealthBarController__onTeamHealthPercentUpdate

- Kind: method
- Signature: (self, percentages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "percentages"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_health_bar_ctrl.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController._onBattleLoadingFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_health_bar_ctrl.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_health_bar_ctrl.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_health_bar_ctrl.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_health_bar_ctrl.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/team_health_bar_ctrl.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_health_bar_ctrl.ViewComponentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

### gui.battle_control.controllers.team_health_bar_ctrl.ViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.ViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_health_bar_ctrl.ViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.ViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_health_bar_ctrl.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/past/utils/__init__.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_health_bar_ctrl.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.battle_control.controllers.team_health_bar_ctrl.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_health_bar_ctrl.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_health_bar_ctrl.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.team_health_bar_ctrl.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.range"
}

### gui.battle_control.controllers.team_health_bar_ctrl.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.range"
}

### gui.battle_control.controllers.team_health_bar_ctrl.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.team_health_bar_ctrl.range"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.team_health_bar_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.team_health_bar_ctrl.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.team_health_bar_ctrl.ITeamHealthBarListener — DECLARES_METHOD → gui.battle_control.controllers.team_health_bar_ctrl.ITeamHealthBarListener.updateTeamHealthPercent (Runtime class dictionary)
- gui.battle_control.controllers.team_health_bar_ctrl.ITeamHealthBarListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController — DECLARES_METHOD → gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController._TeamHealthBarController__handleBattleLoading (Runtime class dictionary)
- gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController — DECLARES_METHOD → gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController._TeamHealthBarController__onTeamHealthPercentUpdate (Runtime class dictionary)
- gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController — DECLARES_METHOD → gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController._onBattleLoadingFinish (Runtime class dictionary)
- gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController — DECLARES_METHOD → gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController — DECLARES_METHOD → gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController — DECLARES_METHOD → gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController — DECLARES_METHOD → gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.team_health_bar_ctrl.TeamHealthBarController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.team_health_bar_ctrl.ViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.team_health_bar_ctrl.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.team_health_bar_ctrl.ViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.team_health_bar_ctrl.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.team_health_bar_ctrl.ViewComponentsController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.team_health_bar_ctrl.range — DECLARES_METHOD → gui.battle_control.controllers.team_health_bar_ctrl.range._newrange__getitem_slice (Runtime class dictionary)
- gui.battle_control.controllers.team_health_bar_ctrl.range — DECLARES_METHOD → gui.battle_control.controllers.team_health_bar_ctrl.range.count (Runtime class dictionary)
- gui.battle_control.controllers.team_health_bar_ctrl.range — DECLARES_METHOD → gui.battle_control.controllers.team_health_bar_ctrl.range.index (Runtime class dictionary)
- gui.battle_control.controllers.team_health_bar_ctrl.range — DECLARES_PROPERTY → gui.battle_control.controllers.team_health_bar_ctrl.range.start (Runtime property descriptor)
- gui.battle_control.controllers.team_health_bar_ctrl.range — DECLARES_PROPERTY → gui.battle_control.controllers.team_health_bar_ctrl.range.step (Runtime property descriptor)
- gui.battle_control.controllers.team_health_bar_ctrl.range — DECLARES_PROPERTY → gui.battle_control.controllers.team_health_bar_ctrl.range.stop (Runtime property descriptor)
- gui.battle_control.controllers.team_health_bar_ctrl.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.battle_control.controllers.team_health_bar_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.team_health_bar_ctrl — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.battle_control.controllers.team_health_bar_ctrl — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:37Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 25 relationships.
