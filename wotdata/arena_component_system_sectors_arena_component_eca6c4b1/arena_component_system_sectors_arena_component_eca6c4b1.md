# arena_component_system.sectors_arena_component runtime API

- Module: arena_component_system.sectors_arena_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:26Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### arena_component_system.sectors_arena_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ClientArenaComponent", 
    "EPIC_BATTLE_TEAM_ID", 
    "Event", 
    "LOG_WARNING", 
    "Math", 
    "PlayerGroup", 
    "SECTOR_STATE", 
    "SectorGroup", 
    "SectorsArenaComponent", 
    "absolute_import", 
    "defaultdict"
  ]
}

### arena_component_system.sectors_arena_component.ClientArenaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addSyncDataCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### arena_component_system.sectors_arena_component.ClientArenaComponent.addSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateType", 
      "argStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.EPIC_BATTLE_TEAM_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.sectors_arena_component.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### arena_component_system.sectors_arena_component.PlayerGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addSector", 
    "destroy", 
    "id", 
    "sectors"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.sectors_arena_component.PlayerGroup.addSector

- Kind: method
- Signature: (self, sector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.PlayerGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.PlayerGroup.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.PlayerGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.PlayerGroup.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.PlayerGroup"
}

### arena_component_system.sectors_arena_component.PlayerGroup.sectors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.PlayerGroup"
}

### arena_component_system.sectors_arena_component.SECTOR_STATE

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

### arena_component_system.sectors_arena_component.SectorGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "IDInPlayerGroup", 
    "_SectorGroup__getWayPointsForSector", 
    "addSector", 
    "calculateSectorBoundaries", 
    "center", 
    "destroy", 
    "endOfTransitionPeriod", 
    "getBound", 
    "getClosestWayPointPosition", 
    "getWaypointsForTeam", 
    "id", 
    "isInSector", 
    "numSubSectors", 
    "playerGroup", 
    "sectors", 
    "state", 
    "updateSector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.sectors_arena_component.SectorGroup.IDInPlayerGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

### arena_component_system.sectors_arena_component.SectorGroup._SectorGroup__getWayPointsForSector

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorGroup.addSector

- Kind: method
- Signature: (self, sector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorGroup.calculateSectorBoundaries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorGroup.center

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

### arena_component_system.sectors_arena_component.SectorGroup.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorGroup.endOfTransitionPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

### arena_component_system.sectors_arena_component.SectorGroup.getBound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorGroup.getClosestWayPointPosition

- Kind: method
- Signature: (self, arenaType, team, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "arenaType", 
      "team", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorGroup.getWaypointsForTeam

- Kind: method
- Signature: (self, arenaType, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaType", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorGroup.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

### arena_component_system.sectors_arena_component.SectorGroup.isInSector

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorGroup.numSubSectors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

### arena_component_system.sectors_arena_component.SectorGroup.playerGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

### arena_component_system.sectors_arena_component.SectorGroup.sectors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

### arena_component_system.sectors_arena_component.SectorGroup.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

### arena_component_system.sectors_arena_component.SectorGroup.updateSector

- Kind: method
- Signature: (self, sector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_SectorsArenaComponent__activateWaypointsForPlayer", 
    "addSector", 
    "currentPlayerSectorId", 
    "destroy", 
    "getActiveWaypointSectorGroupForPlayer", 
    "getActiveWaypointSectorGroupForPlayerGroup", 
    "getAllSectorsForPlayerGroup", 
    "getClosestWayPointForSectorAndTeam", 
    "getNeighbouringSectorIdsByOwnSectorId", 
    "getSectorById", 
    "getSectorGroupById", 
    "getWayPointBorderMarkerRepetitionRules", 
    "playerGroups", 
    "playerSectorGroupChanged", 
    "removeSector", 
    "sectorGroups", 
    "sectors", 
    "setWayPointBorderMarkerRepetitionRules", 
    "updateSector", 
    "updateSectorTransitionTime"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent._SectorsArenaComponent__activateWaypointsForPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.addSector

- Kind: method
- Signature: (self, sector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.currentPlayerSectorId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayerGroup

- Kind: method
- Signature: (self, playerGroupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerGroupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getAllSectorsForPlayerGroup

- Kind: method
- Signature: (self, playerGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getClosestWayPointForSectorAndTeam

- Kind: method
- Signature: (self, sectorID, arenaType, teamID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "sectorID", 
      "arenaType", 
      "teamID", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getNeighbouringSectorIdsByOwnSectorId

- Kind: method
- Signature: (self, ownSectorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ownSectorId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getSectorById

- Kind: method
- Signature: (self, sectorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getSectorGroupById

- Kind: method
- Signature: (self, sectorGroupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorGroupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getWayPointBorderMarkerRepetitionRules

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.playerGroups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.playerSectorGroupChanged

- Kind: method
- Signature: (self, newSectorGroupID, isAllowed, oldSectorGroupID, wasAllowed, physicalSector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "newSectorGroupID", 
      "isAllowed", 
      "oldSectorGroupID", 
      "wasAllowed", 
      "physicalSector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.removeSector

- Kind: method
- Signature: (self, sector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.sectorGroups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.sectors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.setWayPointBorderMarkerRepetitionRules

- Kind: method
- Signature: (self, teamID, rule)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "teamID", 
      "rule"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.updateSector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sector", 
      "oldState"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.SectorsArenaComponent.updateSectorTransitionTime

- Kind: method
- Signature: (self, sector, oldTime, newTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sector", 
      "oldTime", 
      "newTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/sectors_arena_component.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.sectors_arena_component.defaultdict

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- arena_component_system.sectors_arena_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.sectors_arena_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.sectors_arena_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.sectors_arena_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.sectors_arena_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.sectors_arena_component.ClientArenaComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- arena_component_system.sectors_arena_component.EPIC_BATTLE_TEAM_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.sectors_arena_component.PlayerGroup — DECLARES_METHOD → arena_component_system.sectors_arena_component.PlayerGroup.addSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.PlayerGroup — DECLARES_METHOD → arena_component_system.sectors_arena_component.PlayerGroup.destroy (Runtime class dictionary)
- arena_component_system.sectors_arena_component.PlayerGroup — DECLARES_PROPERTY → arena_component_system.sectors_arena_component.PlayerGroup.id (Runtime property descriptor)
- arena_component_system.sectors_arena_component.PlayerGroup — DECLARES_PROPERTY → arena_component_system.sectors_arena_component.PlayerGroup.sectors (Runtime property descriptor)
- arena_component_system.sectors_arena_component.PlayerGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorGroup._SectorGroup__getWayPointsForSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorGroup.addSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorGroup.calculateSectorBoundaries (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorGroup.destroy (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorGroup.getBound (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorGroup.getClosestWayPointPosition (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorGroup.getWaypointsForTeam (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorGroup.isInSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorGroup.updateSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_PROPERTY → arena_component_system.sectors_arena_component.SectorGroup.IDInPlayerGroup (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_PROPERTY → arena_component_system.sectors_arena_component.SectorGroup.center (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_PROPERTY → arena_component_system.sectors_arena_component.SectorGroup.endOfTransitionPeriod (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_PROPERTY → arena_component_system.sectors_arena_component.SectorGroup.id (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_PROPERTY → arena_component_system.sectors_arena_component.SectorGroup.numSubSectors (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_PROPERTY → arena_component_system.sectors_arena_component.SectorGroup.playerGroup (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_PROPERTY → arena_component_system.sectors_arena_component.SectorGroup.sectors (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorGroup — DECLARES_PROPERTY → arena_component_system.sectors_arena_component.SectorGroup.state (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent._SectorsArenaComponent__activateWaypointsForPlayer (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent.addSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayer (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayerGroup (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent.getAllSectorsForPlayerGroup (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent.getClosestWayPointForSectorAndTeam (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent.getNeighbouringSectorIdsByOwnSectorId (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent.getSectorById (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent.getSectorGroupById (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent.getWayPointBorderMarkerRepetitionRules (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent.playerSectorGroupChanged (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent.removeSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent.setWayPointBorderMarkerRepetitionRules (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent.updateSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_METHOD → arena_component_system.sectors_arena_component.SectorsArenaComponent.updateSectorTransitionTime (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_PROPERTY → arena_component_system.sectors_arena_component.SectorsArenaComponent.currentPlayerSectorId (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_PROPERTY → arena_component_system.sectors_arena_component.SectorsArenaComponent.playerGroups (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_PROPERTY → arena_component_system.sectors_arena_component.SectorsArenaComponent.sectorGroups (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — DECLARES_PROPERTY → arena_component_system.sectors_arena_component.SectorsArenaComponent.sectors (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorsArenaComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.sectors_arena_component.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- arena_component_system.sectors_arena_component — IMPORTS → Event (Runtime module namespace reference)
- arena_component_system.sectors_arena_component — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:26Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 54 relationships.
