# gui.battle_control.arena_info.arena_dp runtime API

- Module: gui.battle_control.arena_info.arena_dp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:48Z
- Symbols: 199
- Resources: 0

## Runtime symbols

### gui.battle_control.arena_info.arena_dp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ArenaDataProvider", 
    "EPIC_BATTLE_KEYS", 
    "IArenaDataProvider", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "MULTIPLE_TEAMS_TYPE", 
    "PLAYER_GUI_PROPS", 
    "PLAYER_RANK", 
    "TEAMS_IN_ARENA", 
    "_INVITATION_STATUS", 
    "_OP", 
    "_logger", 
    "absolute_import", 
    "arena_descrs", 
    "arena_vos", 
    "avatar_getter", 
    "dependency", 
    "first", 
    "iteritems", 
    "logging", 
    "operator", 
    "settings", 
    "squad_finder", 
    "viewvalues", 
    "vos_collections"
  ]
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "_ArenaDataProvider__accountVIDs", 
    "_ArenaDataProvider__addVehicleInfoVO", 
    "_ArenaDataProvider__avatarsVIDs", 
    "_ArenaDataProvider__checkRequiredData", 
    "_ArenaDataProvider__description", 
    "_ArenaDataProvider__findSquads", 
    "_ArenaDataProvider__getStateFlag", 
    "_ArenaDataProvider__invitationStatuses", 
    "_ArenaDataProvider__playerTeam", 
    "_ArenaDataProvider__playerVehicleID", 
    "_ArenaDataProvider__setPersonalDataOnce", 
    "_ArenaDataProvider__squadFinder", 
    "_ArenaDataProvider__teamsOnArena", 
    "_ArenaDataProvider__tryToGetRequiredData", 
    "_ArenaDataProvider__vInfoVOs", 
    "_ArenaDataProvider__vStatsVOs", 
    "addVehicleInfo", 
    "buildStatsData", 
    "buildVehiclesData", 
    "clear", 
    "clearInfo", 
    "clearStats", 
    "defaultInfo", 
    "getActiveVehiclesGenerator", 
    "getAlliesVehiclesNumber", 
    "getAllyTeams", 
    "getAllyVehiclesInfoIterator", 
    "getAttachedVehicleID", 
    "getEnemiesVehiclesNumber", 
    "getEnemyTeams", 
    "getMultiTeamsIndexes", 
    "getMultiTeamsType", 
    "getNumberOfSquads", 
    "getNumberOfTeam", 
    "getPersonalDescription", 
    "getPlayerGuiProps", 
    "getPlayerVehicleID", 
    "getReservesModifier", 
    "getSessionIDByVehID", 
    "getSquadSizes", 
    "getTeamIDsIterator", 
    "getTeamsOnArena", 
    "getVehIDByAccDBID", 
    "getVehIDBySessionID", 
    "getVehicleInfo", 
    "getVehicleStats", 
    "getVehiclesCountInPrebattle", 
    "getVehiclesInfoIterator", 
    "getVehiclesItemsGenerator", 
    "getVehiclesStatsIterator", 
    "getWinStatus", 
    "isAlly", 
    "isAllyTeam", 
    "isEnemyTeam", 
    "isGeneral", 
    "isMultipleTeams", 
    "isObserver", 
    "isPlayerObserver", 
    "isRequiredDataExists", 
    "isSquadMan", 
    "isTeamKiller", 
    "isVehiclePresented", 
    "lobbyContext", 
    "switchCurrentTeam", 
    "updateChatCommandState", 
    "updateGameModeSpecificStats", 
    "updateInvitationStatus", 
    "updatePlayerStatus", 
    "updateVehicleDogTag", 
    "updateVehicleInfo", 
    "updateVehicleInteractiveStats", 
    "updateVehicleSpottedStatus", 
    "updateVehicleStats", 
    "updateVehicleStatus"
  ], 
  "bases": [
    "skeletons.gui.battle_session.IArenaDataProvider"
  ]
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__addVehicleInfoVO

- Kind: method
- Signature: (self, vID, vInfoVO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vInfoVO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__checkRequiredData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__findSquads

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exclude"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__getStateFlag

- Kind: method
- Signature: (self, vID, flagName, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "flagName"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__setPersonalDataOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__tryToGetRequiredData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.addVehicleInfo

- Kind: method
- Signature: (self, vehicleID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.buildStatsData

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.buildVehiclesData

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clearInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clearStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.defaultInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getActiveVehiclesGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAlliesVehiclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAllyTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAllyVehiclesInfoIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAttachedVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getEnemiesVehiclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getEnemyTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getMultiTeamsIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getMultiTeamsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getNumberOfSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getNumberOfTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enemy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPersonalDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPlayerGuiProps

- Kind: method
- Signature: (self, vID, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPlayerVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getReservesModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getSessionIDByVehID

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getSquadSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getTeamIDsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getTeamsOnArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehIDByAccDBID

- Kind: method
- Signature: (self, accDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehIDBySessionID

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehicleStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesCountInPrebattle

- Kind: method
- Signature: (self, team, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesInfoIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesItemsGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesStatsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getWinStatus

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isAlly

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isAllyTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isEnemyTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isGeneral

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isMultipleTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isObserver

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isPlayerObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isRequiredDataExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isSquadMan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isTeamKiller

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isVehiclePresented

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.switchCurrentTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateChatCommandState

- Kind: method
- Signature: (self, vID, chatCommandState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "chatCommandState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateGameModeSpecificStats

- Kind: method
- Signature: (self, vehicleID, isStatic, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isStatic", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateInvitationStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "avatarSessionID", 
      "include", 
      "exclude"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updatePlayerStatus

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleDogTag

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleInfo

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleInteractiveStats

- Kind: method
- Signature: (self, iStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleSpottedStatus

- Kind: method
- Signature: (self, vID, spottedStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "spottedStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleStats

- Kind: method
- Signature: (self, vID, vStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleStatus

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_dp.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HAS_RESPAWNS", 
    "PHYSICAL_SECTOR", 
    "PLAYER_GROUP", 
    "RANK", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "addVehicleInfo", 
    "buildStatsData", 
    "buildVehiclesData", 
    "clear", 
    "clearInfo", 
    "clearStats", 
    "defaultInfo", 
    "getActiveVehiclesGenerator", 
    "getAlliesVehiclesNumber", 
    "getAllyTeams", 
    "getAllyVehiclesInfoIterator", 
    "getEnemiesVehiclesNumber", 
    "getEnemyTeams", 
    "getMultiTeamsIndexes", 
    "getMultiTeamsType", 
    "getNumberOfTeam", 
    "getPersonalDescription", 
    "getPlayerGuiProps", 
    "getPlayerVehicleID", 
    "getReservesModifier", 
    "getSessionIDByVehID", 
    "getSquadSizes", 
    "getTeamIDsIterator", 
    "getTeamsOnArena", 
    "getVehIDByAccDBID", 
    "getVehIDBySessionID", 
    "getVehicleInfo", 
    "getVehicleStats", 
    "getVehiclesCountInPrebattle", 
    "getVehiclesInfoIterator", 
    "getVehiclesItemsGenerator", 
    "getVehiclesStatsIterator", 
    "getWinStatus", 
    "isAlly", 
    "isAllyTeam", 
    "isEnemyTeam", 
    "isMultipleTeams", 
    "isObserver", 
    "isPlayerObserver", 
    "isRequiredDataExists", 
    "isSquadMan", 
    "isTeamKiller", 
    "updateChatCommandState", 
    "updateGameModeSpecificStats", 
    "updateInvitationStatus", 
    "updatePlayerStatus", 
    "updateVehicleInfo", 
    "updateVehicleInteractiveStats", 
    "updateVehicleStats", 
    "updateVehicleStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.addVehicleInfo

- Kind: method
- Signature: (self, vehicleID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.buildStatsData

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.buildVehiclesData

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clearInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clearStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.defaultInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getActiveVehiclesGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAlliesVehiclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAllyTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAllyVehiclesInfoIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getEnemiesVehiclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getEnemyTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getMultiTeamsIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getMultiTeamsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getNumberOfTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enemy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPersonalDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPlayerGuiProps

- Kind: method
- Signature: (self, vID, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPlayerVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getReservesModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getSessionIDByVehID

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getSquadSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getTeamIDsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getTeamsOnArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehIDByAccDBID

- Kind: method
- Signature: (self, accDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehIDBySessionID

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehicleStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesCountInPrebattle

- Kind: method
- Signature: (self, team, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesInfoIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesItemsGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesStatsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getWinStatus

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isAlly

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isAllyTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isEnemyTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isMultipleTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isObserver

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isPlayerObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isRequiredDataExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isSquadMan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isTeamKiller

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateChatCommandState

- Kind: method
- Signature: (self, vID, chatCommandState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "chatCommandState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateGameModeSpecificStats

- Kind: method
- Signature: (self, vehicleID, isStatic, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isStatic", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateInvitationStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "avatarSessionID", 
      "include", 
      "exclude"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updatePlayerStatus

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleInfo

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleInteractiveStats

- Kind: method
- Signature: (self, iStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleStats

- Kind: method
- Signature: (self, vID, vStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleStatus

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IArenaDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider"
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext"
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.MULTIPLE_TEAMS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FFA", 
    "MIXED", 
    "TDM", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.arena_dp.PLAYER_RANK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CAPTAIN", 
    "DEFAULT_RANK", 
    "GENERAL", 
    "LIEUTENANT", 
    "MAJOR", 
    "MAX_RANK", 
    "NAMES", 
    "NO_RANK", 
    "PRIVATE", 
    "RANK_BY_NAME", 
    "SERGEANT", 
    "getPlayerRankByName"
  ], 
  "bases": []
}

### gui.battle_control.arena_info.arena_dp.PLAYER_RANK.getPlayerRankByName

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.arena_dp.PLAYER_RANK", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.TEAMS_IN_ARENA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ANY_TEAM", 
    "MAX_TEAMS", 
    "MIN_TEAMS"
  ], 
  "bases": []
}

### gui.battle_control.arena_info.arena_dp._INVITATION_STATUS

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

### gui.battle_control.arena_info.arena_dp._OP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "INVITATION_DELIVERY_STATUS", 
    "NONE", 
    "PLAYER_STATUS", 
    "PREBATTLE_CHANGED", 
    "SORTING", 
    "VEHICLE_INFO", 
    "VEHICLE_ISTATS", 
    "VEHICLE_STATS", 
    "VEHICLE_STATUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.battle_control.arena_info.arena_dp._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_control.arena_info.arena_dp.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.arena_dp.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.arena_info.arena_dp.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__addVehicleInfoVO (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__checkRequiredData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__findSquads (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__getStateFlag (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__setPersonalDataOnce (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider._ArenaDataProvider__tryToGetRequiredData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.buildStatsData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.buildVehiclesData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clearInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.clearStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.defaultInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getActiveVehiclesGenerator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAlliesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAllyTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAllyVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getAttachedVehicleID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getEnemiesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getEnemyTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getMultiTeamsIndexes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getMultiTeamsType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getNumberOfSquads (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getNumberOfTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPersonalDescription (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPlayerGuiProps (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getPlayerVehicleID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getReservesModifier (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getSessionIDByVehID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getSquadSizes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getTeamIDsIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getTeamsOnArena (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehIDByAccDBID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehIDBySessionID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehicleStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesCountInPrebattle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesItemsGenerator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getVehiclesStatsIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.getWinStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isAlly (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isAllyTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isEnemyTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isGeneral (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isMultipleTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isObserver (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isPlayerObserver (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isRequiredDataExists (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isSquadMan (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isTeamKiller (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.isVehiclePresented (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.switchCurrentTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateChatCommandState (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateGameModeSpecificStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateInvitationStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updatePlayerStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleDogTag (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleInteractiveStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleSpottedStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ArenaDataProvider.updateVehicleStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ArenaDataProvider — INHERITS → skeletons.gui.battle_session.IArenaDataProvider (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS.getKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS.getSortingKeys (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.EPIC_BATTLE_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.buildStatsData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.buildVehiclesData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clearInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.clearStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.defaultInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getActiveVehiclesGenerator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAlliesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAllyTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getAllyVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getEnemiesVehiclesNumber (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getEnemyTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getMultiTeamsIndexes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getMultiTeamsType (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getNumberOfTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPersonalDescription (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPlayerGuiProps (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getPlayerVehicleID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getReservesModifier (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getSessionIDByVehID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getSquadSizes (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getTeamIDsIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getTeamsOnArena (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehIDByAccDBID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehIDBySessionID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehicleStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesCountInPrebattle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesInfoIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesItemsGenerator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getVehiclesStatsIterator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.getWinStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isAlly (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isAllyTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isEnemyTeam (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isMultipleTeams (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isObserver (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isPlayerObserver (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isRequiredDataExists (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isSquadMan (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.isTeamKiller (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateChatCommandState (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateGameModeSpecificStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateInvitationStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updatePlayerStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleInfo (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleInteractiveStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IArenaDataProvider.updateVehicleStatus (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IArenaDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.update (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — DECLARES_PROPERTY → gui.battle_control.arena_info.arena_dp.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_control.arena_info.arena_dp.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.MULTIPLE_TEAMS_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp.PLAYER_RANK — DECLARES_METHOD → gui.battle_control.arena_info.arena_dp.PLAYER_RANK.getPlayerRankByName (Runtime class dictionary)
- gui.battle_control.arena_info.arena_dp._INVITATION_STATUS — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp._OP — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.arena_dp — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.arena_info.arena_dp — IMPORTS → gui.battle_control.arena_info.arena_descrs (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → gui.battle_control.arena_info.arena_vos (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → gui.battle_control.arena_info.settings (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → gui.battle_control.arena_info.squad_finder (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.arena_info.arena_dp — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:48Z | runtime_introspection | Read-only REPL inventory: 199 symbols and 202 relationships.
