# frontline.gui.prb_control.entities.epic_battle_training.ctx runtime API

- Module: frontline.gui.prb_control.entities.epic_battle_training.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:38Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### frontline.gui.prb_control.entities.epic_battle_training.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EpicTrainingSettingsCtx", 
    "JoinEpicBattleTrainingCtx", 
    "JoinLegacyCtx", 
    "PREBATTLE_TYPE", 
    "ReprInjector", 
    "TeamSettingsCtx", 
    "_FUNCTIONAL_FLAG", 
    "_REQUEST_TYPE", 
    "absolute_import", 
    "prb_settings"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_EpicTrainingSettingsCtx__arenaTypeID", 
    "_EpicTrainingSettingsCtx__roundLen", 
    "areSettingsChanged", 
    "fetch", 
    "getArenaTypeID", 
    "getRoundLen", 
    "isArenaTypeIDChanged", 
    "isRoundLenChanged", 
    "setArenaTypeID", 
    "setRoundLen"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.areSettingsChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.fetch

- Kind: method
- Signature: (cls, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.getArenaTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.getRoundLen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.isArenaTypeIDChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.isRoundLenChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.setArenaTypeID

- Kind: method
- Signature: (self, arenaTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.setRoundLen

- Kind: method
- Signature: (self, roundLen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roundLen"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/ctx.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinEpicBattleTrainingCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_JoinLegacyCtx__prbClusterId", 
    "_JoinLegacyCtx__prbID", 
    "getBonusType", 
    "getID", 
    "getPrbClusterId", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getPrbClusterId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_TeamSettingsCtx__comment", 
    "_TeamSettingsCtx__isOpened", 
    "_isRequestToCreate", 
    "areSettingsChanged", 
    "getComment", 
    "getRequestType", 
    "isCommentChanged", 
    "isOpened", 
    "isOpenedChanged", 
    "setComment", 
    "setOpened"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.areSettingsChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.isCommentChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.isOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.isOpenedChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.setComment

- Kind: method
- Signature: (self, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "comment"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.setOpened

- Kind: method
- Signature: (self, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOpened"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/ctx.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx._FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### frontline.gui.prb_control.entities.epic_battle_training.ctx._REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.areSettingsChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.fetch (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.getArenaTypeID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.getRoundLen (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.isArenaTypeIDChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.isRoundLenChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.setArenaTypeID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx.setRoundLen (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.EpicTrainingSettingsCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinEpicBattleTrainingCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getBonusType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getPrbClusterId (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx.getRequestType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.JoinLegacyCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector.simple (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector.withParent (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.areSettingsChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.getComment (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.getRequestType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.isCommentChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.isOpened (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.isOpenedChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.setComment (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx — DECLARES_METHOD → frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx.setOpened (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.ctx.TeamSettingsCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.ctx._FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.ctx._REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.ctx — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:38Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 30 relationships.
