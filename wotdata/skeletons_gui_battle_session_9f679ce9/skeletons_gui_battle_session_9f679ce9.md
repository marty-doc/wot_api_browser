# skeletons.gui.battle_session runtime API

- Module: skeletons.gui.battle_session
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:23Z
- Symbols: 249
- Resources: 0

## Runtime symbols

### skeletons.gui.battle_session

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IArenaDataProvider", 
    "IBattleClientCache", 
    "IBattleContext", 
    "IBattleSessionProvider", 
    "IClientArenaVisitor", 
    "IDynamicControllersLocator", 
    "ISharedControllersLocator", 
    "ISquadInvitationsHandler", 
    "absolute_import", 
    "typing"
  ]
}

### skeletons.gui.battle_session.IArenaDataProvider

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

### skeletons.gui.battle_session.IArenaDataProvider.addVehicleInfo

- Kind: method
- Signature: (self, vehicleID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.buildStatsData

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.buildVehiclesData

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.clearInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.clearStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.defaultInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getActiveVehiclesGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getAlliesVehiclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getAllyTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getAllyVehiclesInfoIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getEnemiesVehiclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getEnemyTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getMultiTeamsIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getMultiTeamsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getNumberOfTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getPersonalDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getPlayerGuiProps

- Kind: method
- Signature: (self, vID, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getPlayerVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getReservesModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getSessionIDByVehID

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getSquadSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getTeamIDsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getTeamsOnArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getVehIDByAccDBID

- Kind: method
- Signature: (self, accDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getVehIDBySessionID

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getVehicleStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getVehiclesCountInPrebattle

- Kind: method
- Signature: (self, team, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getVehiclesInfoIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getVehiclesItemsGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getVehiclesStatsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.getWinStatus

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.isAlly

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.isAllyTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.isEnemyTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.isMultipleTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.isObserver

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.isPlayerObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.isRequiredDataExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.isSquadMan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.isTeamKiller

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.updateChatCommandState

- Kind: method
- Signature: (self, vID, chatCommandState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.updateGameModeSpecificStats

- Kind: method
- Signature: (self, vehicleID, isStatic, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.updateInvitationStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.updatePlayerStatus

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.updateVehicleInfo

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.updateVehicleInteractiveStats

- Kind: method
- Signature: (self, iStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.updateVehicleStats

- Kind: method
- Signature: (self, vID, vStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IArenaDataProvider.updateVehicleStatus

- Kind: method
- Signature: (self, vID, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IArenaDataProvider", 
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

### skeletons.gui.battle_session.IBattleClientCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "clear", 
    "getRecord", 
    "load", 
    "save"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.battle_session.IBattleClientCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleClientCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleClientCache.getRecord

- Kind: method
- Signature: (self, recordClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleClientCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recordClass"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleClientCache.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleClientCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleClientCache.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleClientCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "createPlayerFullNameFormatter", 
    "extractLastArenaWinStatus", 
    "getArenaDP", 
    "getArenaDescriptionString", 
    "getArenaFrameLabel", 
    "getArenaRespawnIcon", 
    "getArenaScreenIcon", 
    "getArenaSmallIcon", 
    "getArenaTypeName", 
    "getArenaWinString", 
    "getBattleTypeIconPathBig", 
    "getBattleTypeIconPathSmall", 
    "getGuiEventType", 
    "getPlayerFullName", 
    "getPlayerFullNameParts", 
    "getPlayerGuiProps", 
    "getPlayerName", 
    "getSelectedQuestIDs", 
    "getSelectedQuestInfo", 
    "getSessionIDByVehID", 
    "getTeamName", 
    "getVehIDBySessionID", 
    "getVehicleInfo", 
    "hasSquadRestrictions", 
    "isAlly", 
    "isCurrentPlayer", 
    "isEnemy", 
    "isInTeam", 
    "isInvitationEnabled", 
    "isObserver", 
    "isPlayerObserver", 
    "isSquadMan", 
    "isTeamKiller", 
    "resetPlayerFullNameFormatter", 
    "setLastArenaWinStatus", 
    "setPlayerFullNameFormatter", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.battle_session.IBattleContext.createPlayerFullNameFormatter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "showVehShortName", 
      "showClan", 
      "showRegion"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.extractLastArenaWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getArenaDescriptionString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 908, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getArenaFrameLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getArenaRespawnIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getArenaScreenIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getArenaSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 941, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getArenaTypeName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getArenaWinString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getBattleTypeIconPathBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getBattleTypeIconPathSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getGuiEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID", 
      "pName", 
      "showVehShortName", 
      "showClan", 
      "showRegion"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getPlayerFullNameParts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID", 
      "pName", 
      "showVehShortName", 
      "showClan", 
      "showRegion"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getPlayerGuiProps

- Kind: method
- Signature: (self, vID, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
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
    "first_line": 902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getPlayerName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getSelectedQuestIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getSelectedQuestInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getSessionIDByVehID

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getTeamName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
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
    "first_line": 938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getVehIDBySessionID

- Kind: method
- Signature: (self, avatarSessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.getVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.hasSquadRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 929, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.isAlly

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.isCurrentPlayer

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.isEnemy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.isInTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "teamIdx", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.isInvitationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.isObserver

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.isPlayerObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.isSquadMan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.isTeamKiller

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "avatarSessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.resetPlayerFullNameFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.setLastArenaWinStatus

- Kind: method
- Signature: (self, winStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "winStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.setPlayerFullNameFormatter

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.start

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleContext.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IBattleSessionProvider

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

### skeletons.gui.battle_session.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

### skeletons.gui.battle_session.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

### skeletons.gui.battle_session.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

### skeletons.gui.battle_session.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

### skeletons.gui.battle_session.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

### skeletons.gui.battle_session.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider"
}

### skeletons.gui.battle_session.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IBattleSessionProvider", 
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

### skeletons.gui.battle_session.IClientArenaVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "bonus", 
    "clear", 
    "extra", 
    "getArenaBonusType", 
    "getArenaExtraData", 
    "getArenaGuiType", 
    "getArenaIcon", 
    "getArenaModifiers", 
    "getArenaPeriod", 
    "getArenaPeriodAdditionalInfo", 
    "getArenaPeriodEndTime", 
    "getArenaPeriodLength", 
    "getArenaPositions", 
    "getArenaStatistics", 
    "getArenaSubscription", 
    "getArenaType", 
    "getArenaUniqueID", 
    "getArenaVehicles", 
    "getComponentSystem", 
    "getRoundLength", 
    "getTeamSpawnPoints", 
    "getTeamSpawnPointsIterator", 
    "getVehicleCircularAoiRadius", 
    "getVisibilityMaxRadius", 
    "getVisibilityMinRadius", 
    "gui", 
    "hasBattleNotifier", 
    "hasCommendationsMessages", 
    "hasDogTag", 
    "hasDynSquads", 
    "hasGameEndMessage", 
    "hasHealthBar", 
    "hasLiveTags", 
    "hasPlayerGroups", 
    "hasPointsOfInterest", 
    "hasRage", 
    "hasRespawns", 
    "hasW2gtTag", 
    "isArenaFogOfWarEnabled", 
    "isArenaInWaiting", 
    "isArenaLeaveAllowed", 
    "isBattleEndWarningEnabled", 
    "isEnableExternalRespawn", 
    "isSoloTeam", 
    "modifiers", 
    "type", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.battle_session.IClientArenaVisitor.bonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

### skeletons.gui.battle_session.IClientArenaVisitor.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.extra

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaExtraData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaGuiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subdir"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriodAdditionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriodEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriodLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaPositions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaUniqueID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getArenaVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getComponentSystem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getRoundLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getTeamSpawnPoints

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getTeamSpawnPointsIterator

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getVehicleCircularAoiRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getVisibilityMaxRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.getVisibilityMinRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

### skeletons.gui.battle_session.IClientArenaVisitor.hasBattleNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.hasCommendationsMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.hasDogTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.hasDynSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.hasGameEndMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.hasHealthBar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.hasLiveTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.hasPlayerGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.hasPointsOfInterest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.hasRage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.hasRespawns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.hasW2gtTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.isArenaFogOfWarEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.isArenaInWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.isArenaLeaveAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.isBattleEndWarningEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.isEnableExternalRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.isSoloTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IClientArenaVisitor.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

### skeletons.gui.battle_session.IClientArenaVisitor.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

### skeletons.gui.battle_session.IClientArenaVisitor.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IClientArenaVisitor"
}

### skeletons.gui.battle_session.IDynamicControllersLocator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "appearanceCache", 
    "battleField", 
    "battleHints", 
    "battleNotifier", 
    "commendationsMessagesController", 
    "deathScreen", 
    "debug", 
    "dogTags", 
    "dynSquads", 
    "gameNotifications", 
    "getControllerByID", 
    "maps", 
    "missions", 
    "overrideSettingsController", 
    "pointsOfInterest", 
    "prebattleHighlightsController", 
    "prebattleSetup", 
    "progressTimer", 
    "progression", 
    "radar", 
    "repair", 
    "respawn", 
    "shotsResultSound", 
    "soundPlayers", 
    "spawn", 
    "teamBases", 
    "vehicleCount", 
    "vseHUDSettings", 
    "w2GTBattleController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.battle_session.IDynamicControllersLocator.appearanceCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.battleField

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.battleHints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.battleNotifier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.commendationsMessagesController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.deathScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.debug

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.dogTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.dynSquads

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.gameNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.getControllerByID

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.IDynamicControllersLocator.maps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.overrideSettingsController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.pointsOfInterest

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.prebattleHighlightsController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.prebattleSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.progressTimer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.radar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.repair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.respawn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.shotsResultSound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.soundPlayers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.spawn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.teamBases

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.vehicleCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.vseHUDSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.IDynamicControllersLocator.w2GTBattleController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.IDynamicControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "aimingSounds", 
    "ammo", 
    "anonymizerFakesCtrl", 
    "areaMarker", 
    "arenaBorder", 
    "arenaLoad", 
    "arenaPeriod", 
    "armorFlashlight", 
    "autoShootCtrl", 
    "battleSpamCtrl", 
    "calloutCtrl", 
    "chatCommands", 
    "crosshair", 
    "deathzones", 
    "drrScale", 
    "equipments", 
    "feedback", 
    "hitDirection", 
    "ingameHelp", 
    "killCamCtrl", 
    "mapZones", 
    "messages", 
    "optionalDevices", 
    "personalEfficiencyCtrl", 
    "prebattleSetups", 
    "privateStats", 
    "questProgress", 
    "spectator", 
    "spottingIndicatorsCtrl", 
    "vehiclePassenger", 
    "vehicleState", 
    "vehiclesTracking", 
    "viewPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.battle_session.ISharedControllersLocator.aimingSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.ammo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.anonymizerFakesCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.areaMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.arenaBorder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.arenaLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.arenaPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.armorFlashlight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.autoShootCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.battleSpamCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.calloutCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.chatCommands

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.crosshair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.deathzones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.drrScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.equipments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.feedback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.hitDirection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.ingameHelp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.killCamCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.mapZones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.messages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.optionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.personalEfficiencyCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.prebattleSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.privateStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.questProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.spectator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.spottingIndicatorsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.vehiclePassenger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.vehiclesTracking

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISharedControllersLocator.viewPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.battle_session.ISharedControllersLocator"
}

### skeletons.gui.battle_session.ISquadInvitationsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "accept", 
    "clear", 
    "reject", 
    "send"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.battle_session.ISquadInvitationsHandler.accept

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.ISquadInvitationsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.ISquadInvitationsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.ISquadInvitationsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.ISquadInvitationsHandler.reject

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.ISquadInvitationsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_session.ISquadInvitationsHandler.send

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_session.ISquadInvitationsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 320, 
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

- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.addVehicleInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.buildStatsData (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.buildVehiclesData (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.clear (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.clearInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.clearStats (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.defaultInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getActiveVehiclesGenerator (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getAlliesVehiclesNumber (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getAllyTeams (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getAllyVehiclesInfoIterator (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getEnemiesVehiclesNumber (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getEnemyTeams (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getMultiTeamsIndexes (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getMultiTeamsType (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getNumberOfTeam (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getPersonalDescription (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getPlayerGuiProps (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getPlayerVehicleID (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getReservesModifier (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getSessionIDByVehID (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getSquadSizes (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getTeamIDsIterator (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getTeamsOnArena (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getVehIDByAccDBID (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getVehIDBySessionID (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getVehicleInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getVehicleStats (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getVehiclesCountInPrebattle (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getVehiclesInfoIterator (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getVehiclesItemsGenerator (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getVehiclesStatsIterator (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.getWinStatus (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.isAlly (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.isAllyTeam (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.isEnemyTeam (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.isMultipleTeams (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.isObserver (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.isPlayerObserver (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.isRequiredDataExists (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.isSquadMan (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.isTeamKiller (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.updateChatCommandState (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.updateGameModeSpecificStats (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.updateInvitationStatus (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.updatePlayerStatus (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.updateVehicleInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.updateVehicleInteractiveStats (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.updateVehicleStats (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — DECLARES_METHOD → skeletons.gui.battle_session.IArenaDataProvider.updateVehicleStatus (Runtime class dictionary)
- skeletons.gui.battle_session.IArenaDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session.IBattleClientCache — DECLARES_METHOD → skeletons.gui.battle_session.IBattleClientCache.clear (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleClientCache — DECLARES_METHOD → skeletons.gui.battle_session.IBattleClientCache.getRecord (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleClientCache — DECLARES_METHOD → skeletons.gui.battle_session.IBattleClientCache.load (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleClientCache — DECLARES_METHOD → skeletons.gui.battle_session.IBattleClientCache.save (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleClientCache — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.createPlayerFullNameFormatter (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.extractLastArenaWinStatus (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getArenaDP (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getArenaDescriptionString (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getArenaFrameLabel (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getArenaRespawnIcon (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getArenaScreenIcon (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getArenaSmallIcon (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getArenaTypeName (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getArenaWinString (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getBattleTypeIconPathBig (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getBattleTypeIconPathSmall (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getGuiEventType (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getPlayerFullName (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getPlayerFullNameParts (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getPlayerGuiProps (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getPlayerName (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getSelectedQuestIDs (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getSelectedQuestInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getSessionIDByVehID (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getTeamName (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getVehIDBySessionID (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.getVehicleInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.hasSquadRestrictions (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.isAlly (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.isCurrentPlayer (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.isEnemy (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.isInTeam (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.isInvitationEnabled (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.isObserver (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.isPlayerObserver (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.isSquadMan (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.isTeamKiller (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.resetPlayerFullNameFormatter (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.setLastArenaWinStatus (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.setPlayerFullNameFormatter (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.start (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — DECLARES_METHOD → skeletons.gui.battle_session.IBattleContext.stop (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleContext — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.exit (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.getCtx (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.start (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.stop (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_METHOD → skeletons.gui.battle_session.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_PROPERTY → skeletons.gui.battle_session.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_PROPERTY → skeletons.gui.battle_session.IBattleSessionProvider.battleCache (Runtime property descriptor)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_PROPERTY → skeletons.gui.battle_session.IBattleSessionProvider.dynamic (Runtime property descriptor)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_PROPERTY → skeletons.gui.battle_session.IBattleSessionProvider.invitations (Runtime property descriptor)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_PROPERTY → skeletons.gui.battle_session.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- skeletons.gui.battle_session.IBattleSessionProvider — DECLARES_PROPERTY → skeletons.gui.battle_session.IBattleSessionProvider.shared (Runtime property descriptor)
- skeletons.gui.battle_session.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.clear (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getArenaBonusType (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getArenaExtraData (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getArenaGuiType (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getArenaIcon (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getArenaModifiers (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriod (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriodAdditionalInfo (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriodEndTime (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getArenaPeriodLength (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getArenaPositions (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getArenaStatistics (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getArenaSubscription (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getArenaType (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getArenaUniqueID (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getArenaVehicles (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getComponentSystem (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getRoundLength (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getTeamSpawnPoints (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getTeamSpawnPointsIterator (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getVehicleCircularAoiRadius (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getVisibilityMaxRadius (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.getVisibilityMinRadius (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.hasBattleNotifier (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.hasCommendationsMessages (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.hasDogTag (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.hasDynSquads (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.hasGameEndMessage (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.hasHealthBar (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.hasLiveTags (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.hasPlayerGroups (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.hasPointsOfInterest (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.hasRage (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.hasRespawns (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.hasW2gtTag (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.isArenaFogOfWarEnabled (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.isArenaInWaiting (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.isArenaLeaveAllowed (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.isBattleEndWarningEnabled (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.isEnableExternalRespawn (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_METHOD → skeletons.gui.battle_session.IClientArenaVisitor.isSoloTeam (Runtime class dictionary)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_PROPERTY → skeletons.gui.battle_session.IClientArenaVisitor.bonus (Runtime property descriptor)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_PROPERTY → skeletons.gui.battle_session.IClientArenaVisitor.extra (Runtime property descriptor)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_PROPERTY → skeletons.gui.battle_session.IClientArenaVisitor.gui (Runtime property descriptor)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_PROPERTY → skeletons.gui.battle_session.IClientArenaVisitor.modifiers (Runtime property descriptor)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_PROPERTY → skeletons.gui.battle_session.IClientArenaVisitor.type (Runtime property descriptor)
- skeletons.gui.battle_session.IClientArenaVisitor — DECLARES_PROPERTY → skeletons.gui.battle_session.IClientArenaVisitor.vehicles (Runtime property descriptor)
- skeletons.gui.battle_session.IClientArenaVisitor — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_METHOD → skeletons.gui.battle_session.IDynamicControllersLocator.getControllerByID (Runtime class dictionary)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.appearanceCache (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.battleField (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.battleHints (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.battleNotifier (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.commendationsMessagesController (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.deathScreen (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.debug (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.dogTags (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.dynSquads (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.gameNotifications (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.maps (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.missions (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.overrideSettingsController (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.pointsOfInterest (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.prebattleHighlightsController (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.prebattleSetup (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.progressTimer (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.progression (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.radar (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.repair (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.respawn (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.shotsResultSound (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.soundPlayers (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.spawn (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.teamBases (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.vehicleCount (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.vseHUDSettings (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.IDynamicControllersLocator.w2GTBattleController (Runtime property descriptor)
- skeletons.gui.battle_session.IDynamicControllersLocator — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.aimingSounds (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.ammo (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.anonymizerFakesCtrl (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.areaMarker (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.arenaBorder (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.arenaLoad (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.arenaPeriod (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.armorFlashlight (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.autoShootCtrl (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.battleSpamCtrl (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.calloutCtrl (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.chatCommands (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.crosshair (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.deathzones (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.drrScale (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.equipments (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.feedback (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.hitDirection (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.ingameHelp (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.killCamCtrl (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.mapZones (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.messages (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.optionalDevices (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.personalEfficiencyCtrl (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.prebattleSetups (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.privateStats (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.questProgress (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.spectator (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.spottingIndicatorsCtrl (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.vehiclePassenger (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.vehicleState (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.vehiclesTracking (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — DECLARES_PROPERTY → skeletons.gui.battle_session.ISharedControllersLocator.viewPoints (Runtime property descriptor)
- skeletons.gui.battle_session.ISharedControllersLocator — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session.ISquadInvitationsHandler — DECLARES_METHOD → skeletons.gui.battle_session.ISquadInvitationsHandler.accept (Runtime class dictionary)
- skeletons.gui.battle_session.ISquadInvitationsHandler — DECLARES_METHOD → skeletons.gui.battle_session.ISquadInvitationsHandler.clear (Runtime class dictionary)
- skeletons.gui.battle_session.ISquadInvitationsHandler — DECLARES_METHOD → skeletons.gui.battle_session.ISquadInvitationsHandler.reject (Runtime class dictionary)
- skeletons.gui.battle_session.ISquadInvitationsHandler — DECLARES_METHOD → skeletons.gui.battle_session.ISquadInvitationsHandler.send (Runtime class dictionary)
- skeletons.gui.battle_session.ISquadInvitationsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_session — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:23Z | runtime_introspection | Read-only REPL inventory: 249 symbols and 249 relationships.
