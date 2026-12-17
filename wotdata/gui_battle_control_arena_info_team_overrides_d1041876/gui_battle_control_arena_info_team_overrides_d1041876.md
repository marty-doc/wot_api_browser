# gui.battle_control.arena_info.team_overrides runtime API

- Module: gui.battle_control.arena_info.team_overrides
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:52Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.battle_control.arena_info.team_overrides

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "DefaultTeamOverrides", 
    "PersonalInfo", 
    "PlayerTeamOverrides", 
    "VOIP", 
    "VehicleActions", 
    "_DELIVERY_STATUS", 
    "_P_STATUS", 
    "absolute_import", 
    "avatar_getter", 
    "makeOverrides", 
    "settings"
  ]
}

### gui.battle_control.arena_info.team_overrides.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "clear", 
    "getAction", 
    "getColorScheme", 
    "getInvitationDeliveryStatus", 
    "getPlayerStatus", 
    "isPersonalSquad", 
    "isPlayerSelected", 
    "isPostmortemView", 
    "isReplayPlaying", 
    "isTeamKiller", 
    "personal", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.getAction

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.getColorScheme

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.getInvitationDeliveryStatus

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.getPlayerStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "isTeamKiller"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.isPersonalSquad

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.isPlayerSelected

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.isPostmortemView

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.isTeamKiller

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.PersonalInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "changeSelected", 
    "isOtherSelected", 
    "prebattleID", 
    "realName", 
    "selectedID", 
    "teamKillSuspected", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.team_overrides.PersonalInfo.changeSelected

- Kind: method
- Signature: (self, selectedID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.PersonalInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.PersonalInfo.isOtherSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PlayerTeamOverrides__isVoipSupported", 
    "getAction", 
    "getColorScheme", 
    "getInvitationDeliveryStatus", 
    "getPlayerStatus", 
    "isPersonalSquad", 
    "isPlayerSelected"
  ], 
  "bases": [
    "gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides"
  ]
}

### gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides.getAction

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides.getColorScheme

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides.getInvitationDeliveryStatus

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides.getPlayerStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "isTeamKiller"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides.isPersonalSquad

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides.isPlayerSelected

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.VehicleActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_VehicleActions__ACTIONS", 
    "getBitMask", 
    "isHunting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.team_overrides.VehicleActions.getBitMask

- Kind: method
- Signature: (actions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.VehicleActions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 1163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides.VehicleActions.isHunting

- Kind: method
- Signature: (actions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.team_overrides.VehicleActions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 1173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.team_overrides._DELIVERY_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FORBIDDEN_BY_RECEIVER", 
    "FORBIDDEN_BY_SENDER", 
    "NONE", 
    "RECEIVED_FROM", 
    "RECEIVED_INACTIVE", 
    "SENT_INACTIVE", 
    "SENT_TO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.battle_control.arena_info.team_overrides._P_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "IS_ACTION_DISABLED", 
    "IS_PLAYER_SELECTED", 
    "IS_SQUAD_MAN", 
    "IS_SQUAD_PERSONAL", 
    "IS_TEAM_KILLER", 
    "IS_VOIP_DISABLED"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.battle_control.arena_info.team_overrides.makeOverrides

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "isEnemy", 
      "team", 
      "personal", 
      "arenaVisitor", 
      "isReplayPlaying"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/team_overrides.py", 
    "first_line": 128, 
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

- gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.clear (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.getAction (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.getColorScheme (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.getInvitationDeliveryStatus (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.getPlayerStatus (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.isPersonalSquad (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.isPlayerSelected (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.isPostmortemView (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides.isTeamKiller (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.team_overrides.PersonalInfo — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.PersonalInfo.changeSelected (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.PersonalInfo — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.PersonalInfo.isOtherSelected (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.PersonalInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides.getAction (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides.getColorScheme (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides.getInvitationDeliveryStatus (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides.getPlayerStatus (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides.isPersonalSquad (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides.isPlayerSelected (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.PlayerTeamOverrides — INHERITS → gui.battle_control.arena_info.team_overrides.DefaultTeamOverrides (Runtime class __bases__)
- gui.battle_control.arena_info.team_overrides.VehicleActions — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.VehicleActions.getBitMask (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.VehicleActions — DECLARES_METHOD → gui.battle_control.arena_info.team_overrides.VehicleActions.isHunting (Runtime class dictionary)
- gui.battle_control.arena_info.team_overrides.VehicleActions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.team_overrides._DELIVERY_STATUS — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.team_overrides._P_STATUS — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.team_overrides — IMPORTS → VOIP (Runtime module namespace reference)
- gui.battle_control.arena_info.team_overrides — IMPORTS → gui.battle_control.arena_info.settings (Runtime module namespace reference)
- gui.battle_control.arena_info.team_overrides — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:52Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 28 relationships.
