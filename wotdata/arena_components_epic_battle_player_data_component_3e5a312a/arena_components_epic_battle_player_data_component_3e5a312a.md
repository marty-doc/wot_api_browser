# arena_components.epic_battle_player_data_component runtime API

- Module: arena_components.epic_battle_player_data_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:28Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### arena_components.epic_battle_player_data_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "ARENA_SYNC_OBJECTS", 
    "BigWorld", 
    "EpicBattlePlayerDataComponent", 
    "Event", 
    "LOG_CURRENT_EXCEPTION", 
    "PlayerDataComponent", 
    "SECTOR_STATE", 
    "absolute_import", 
    "avatar_getter", 
    "defaultdict", 
    "g_playerEvents", 
    "viewitems"
  ]
}

### arena_components.epic_battle_player_data_component.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### arena_components.epic_battle_player_data_component.ARENA_SYNC_OBJECTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BR_DEATH_ZONE", 
    "FRONT_LINE", 
    "OVERTIME", 
    "PLAYER_GROUP", 
    "PLAYER_RANK", 
    "RESPAWN", 
    "SECTOR", 
    "SMOKE"
  ], 
  "bases": []
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_EpicBattlePlayerDataComponent__getHQSectorID", 
    "_EpicBattlePlayerDataComponent__getPlayerLives", 
    "_EpicBattlePlayerDataComponent__getPlayerSectorID", 
    "_EpicBattlePlayerDataComponent__getRespawnLane", 
    "_EpicBattlePlayerDataComponent__onFrontlineCenterOfMassUpdated", 
    "_EpicBattlePlayerDataComponent__onLiveUpdateTimerUpdated", 
    "_EpicBattlePlayerDataComponent__onLivesPerTeamGroupUpdated", 
    "_EpicBattlePlayerDataComponent__onPlayerOutOfLivesAdded", 
    "_EpicBattlePlayerDataComponent__onPlayerOutOfLivesDeleted", 
    "_EpicBattlePlayerDataComponent__onRespawnOffsetsUpdated", 
    "_EpicBattlePlayerDataComponent__updatePlayerOutOfLives", 
    "_EpicBattlePlayerDataComponent__vehiclePlayerSectorUpdated", 
    "_vehiclePlayerGroupsUpdated", 
    "activate", 
    "deactivate", 
    "getFrontlineCenters", 
    "getGameTimeToAddPerCapture", 
    "getGameTimeToAddWhenAllCaptured", 
    "getPhysicalLaneForVehicle", 
    "getPhysicalSectorForAllVehicles", 
    "getPhysicalSectorForVehicle", 
    "getPlayerGroupForPlayer", 
    "getPlayerGroupForVehicle", 
    "getPlayerInHQSector", 
    "getPlayerLivesForTeam", 
    "getPlayerLivesForTeamAndGroup", 
    "getPlayersForTeamAndGroup", 
    "getRespawnOffsetsForTeam", 
    "hqSectorID", 
    "physicalLane", 
    "physicalSectorGroup", 
    "playerLives", 
    "playerSectorID", 
    "playerXP", 
    "reinforcementTimer", 
    "respawnLane", 
    "setPhysicalLane", 
    "setPlayerLaneByPlayerGroups", 
    "setPlayerXP", 
    "setPurchasedAbilities"
  ], 
  "bases": [
    "arena_components.player_data_component.PlayerDataComponent"
  ]
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getHQSectorID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerLives

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerSectorID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getRespawnLane

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onFrontlineCenterOfMassUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLiveUpdateTimerUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLivesPerTeamGroupUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesAdded

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesDeleted

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onRespawnOffsetsUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__updatePlayerOutOfLives

- Kind: method
- Signature: (self, playerList, hasRespawns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerList", 
      "hasRespawns"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__vehiclePlayerSectorUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._vehiclePlayerGroupsUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getFrontlineCenters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getGameTimeToAddPerCapture

- Kind: method
- Signature: (self, idInPlayerGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idInPlayerGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getGameTimeToAddWhenAllCaptured

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPhysicalLaneForVehicle

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPhysicalSectorForAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPhysicalSectorForVehicle

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerGroupForPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerGroupForVehicle

- Kind: method
- Signature: (self, vId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerInHQSector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerLivesForTeam

- Kind: method
- Signature: (self, teamId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerLivesForTeamAndGroup

- Kind: method
- Signature: (self, teamId, groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "teamId", 
      "groupId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayersForTeamAndGroup

- Kind: method
- Signature: (self, teamId, groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "teamId", 
      "groupId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getRespawnOffsetsForTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.hqSectorID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.physicalLane

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.physicalSectorGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.playerLives

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.playerSectorID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.playerXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.reinforcementTimer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.respawnLane

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent"
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPhysicalLane

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lane", 
      "groupID", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPlayerLaneByPlayerGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPlayerXP

- Kind: method
- Signature: (self, xp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPurchasedAbilities

- Kind: method
- Signature: (self, purchasedAbilities)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "purchasedAbilities"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/epic_battle_player_data_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.PlayerDataComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PlayerDataComponent__getPlayerGroups", 
    "_PlayerDataComponent__getPlayerRank", 
    "_PlayerDataComponent__onTeamRanksUpdated", 
    "_vehiclePlayerGroupsUpdated", 
    "activate", 
    "deactivate", 
    "getPlayerGroupForPlayer", 
    "getPlayerGroupForVehicle", 
    "getTresholdForRanks", 
    "playerGroups", 
    "playerGroupsEnabled", 
    "playerIngameRanksEnabled", 
    "playerRank"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### arena_components.epic_battle_player_data_component.PlayerDataComponent._PlayerDataComponent__getPlayerGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.PlayerDataComponent._PlayerDataComponent__getPlayerRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.PlayerDataComponent._PlayerDataComponent__onTeamRanksUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.PlayerDataComponent._vehiclePlayerGroupsUpdated

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.PlayerDataComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.PlayerDataComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.PlayerDataComponent.getPlayerGroupForPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.PlayerDataComponent.getPlayerGroupForVehicle

- Kind: method
- Signature: (self, vId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.PlayerDataComponent.getTresholdForRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.PlayerDataComponent.playerGroups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

### arena_components.epic_battle_player_data_component.PlayerDataComponent.playerGroupsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

### arena_components.epic_battle_player_data_component.PlayerDataComponent.playerIngameRanksEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/arena_components/player_data_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_components.epic_battle_player_data_component.PlayerDataComponent.playerRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.epic_battle_player_data_component.PlayerDataComponent"
}

### arena_components.epic_battle_player_data_component.SECTOR_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BOMBING", 
    "CAPTURED", 
    "CLOSED", 
    "OPEN", 
    "TRANSITION"
  ], 
  "bases": []
}

### arena_components.epic_battle_player_data_component.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### arena_components.epic_battle_player_data_component.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### arena_components.epic_battle_player_data_component.viewitems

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
    "first_line": 272, 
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

- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getHQSectorID (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerLives (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerSectorID (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getRespawnLane (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onFrontlineCenterOfMassUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLiveUpdateTimerUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLivesPerTeamGroupUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesAdded (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesDeleted (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onRespawnOffsetsUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__updatePlayerOutOfLives (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__vehiclePlayerSectorUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent._vehiclePlayerGroupsUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.activate (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.deactivate (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getFrontlineCenters (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getGameTimeToAddPerCapture (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getGameTimeToAddWhenAllCaptured (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPhysicalLaneForVehicle (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPhysicalSectorForAllVehicles (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPhysicalSectorForVehicle (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerGroupForPlayer (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerGroupForVehicle (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerInHQSector (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerLivesForTeam (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayerLivesForTeamAndGroup (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getPlayersForTeamAndGroup (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.getRespawnOffsetsForTeam (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPhysicalLane (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPlayerLaneByPlayerGroups (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPlayerXP (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.setPurchasedAbilities (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.hqSectorID (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.physicalLane (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.physicalSectorGroup (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.playerLives (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.playerSectorID (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.playerXP (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.reinforcementTimer (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — DECLARES_PROPERTY → arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent.respawnLane (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.EpicBattlePlayerDataComponent — INHERITS → arena_components.player_data_component.PlayerDataComponent (Runtime class __bases__)
- arena_components.epic_battle_player_data_component.PlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.PlayerDataComponent._PlayerDataComponent__getPlayerGroups (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.PlayerDataComponent._PlayerDataComponent__getPlayerRank (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.PlayerDataComponent._PlayerDataComponent__onTeamRanksUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.PlayerDataComponent._vehiclePlayerGroupsUpdated (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.PlayerDataComponent.activate (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.PlayerDataComponent.deactivate (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.PlayerDataComponent.getPlayerGroupForPlayer (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.PlayerDataComponent.getPlayerGroupForVehicle (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.PlayerDataComponent.getTresholdForRanks (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent — DECLARES_METHOD → arena_components.epic_battle_player_data_component.PlayerDataComponent.playerIngameRanksEnabled (Runtime class dictionary)
- arena_components.epic_battle_player_data_component.PlayerDataComponent — DECLARES_PROPERTY → arena_components.epic_battle_player_data_component.PlayerDataComponent.playerGroups (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.PlayerDataComponent — DECLARES_PROPERTY → arena_components.epic_battle_player_data_component.PlayerDataComponent.playerGroupsEnabled (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.PlayerDataComponent — DECLARES_PROPERTY → arena_components.epic_battle_player_data_component.PlayerDataComponent.playerRank (Runtime property descriptor)
- arena_components.epic_battle_player_data_component.PlayerDataComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.epic_battle_player_data_component.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- arena_components.epic_battle_player_data_component — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- arena_components.epic_battle_player_data_component — IMPORTS → BigWorld (Runtime module namespace reference)
- arena_components.epic_battle_player_data_component — IMPORTS → Event (Runtime module namespace reference)
- arena_components.epic_battle_player_data_component — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:28Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 60 relationships.
