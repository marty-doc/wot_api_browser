# arena_component_system.epic_sector_warning_component runtime API

- Module: arena_component_system.epic_sector_warning_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:24Z
- Symbols: 124
- Resources: 0

## Runtime symbols

### arena_component_system.epic_sector_warning_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "AAD", 
    "ADJACENT_MAPPED_STATES_TO_EDGE_STATE", 
    "BigWorld", 
    "BorderVisual", 
    "CallbackDelayer", 
    "ClientArenaComponent", 
    "EPIC_BATTLE_TEAM_ID", 
    "EpicSectorWarningComponent", 
    "Event", 
    "LOG_WARNING", 
    "MAPPED_SECTOR_STATE", 
    "MAX_NUM_NODES", 
    "SECTOR_EDGE_STATE", 
    "SECTOR_STATE", 
    "SECTOR_STATE_TO_MAPPED_STATE", 
    "SectorBorderVisualisation", 
    "Vector2", 
    "Vector3", 
    "WARNING_TYPE", 
    "_ProtectionZoneSetting", 
    "_SectorGroupEdge", 
    "_SectorGroupNode", 
    "_SectorWarning", 
    "absolute_import", 
    "copysign", 
    "decomposeEdgeId", 
    "defaultdict", 
    "g_playerEvents", 
    "getArena", 
    "getPlayerTeam", 
    "lmap", 
    "makeEdgeId", 
    "math", 
    "partial", 
    "viewitems", 
    "weakref"
  ]
}

### arena_component_system.epic_sector_warning_component.AAD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FROM_NAME", 
    "MINUS_X", 
    "MINUS_Z", 
    "OPPOSITE", 
    "PLUS_X", 
    "PLUS_Z", 
    "RANGE", 
    "TO_COORDINATES", 
    "_AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal", 
    "getBoundingBoxSegmentByDirection", 
    "getBoundingBoxSegmentByDirection3D", 
    "toVector"
  ], 
  "bases": []
}

### arena_component_system.epic_sector_warning_component.AAD._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal

- Kind: method
- Signature: (bounds, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.AAD", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bounds", 
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.AAD.getBoundingBoxSegmentByDirection

- Kind: method
- Signature: (bounds, dir)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.AAD", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bounds", 
      "dir"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.AAD.getBoundingBoxSegmentByDirection3D

- Kind: method
- Signature: (bounds, dir)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.AAD", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bounds", 
      "dir"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.AAD.toVector

- Kind: method
- Signature: (direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.AAD", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.BorderVisual

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BorderVisual__DEFAULT_DASH_COLOR", 
    "_BorderVisual__DEFAULT_DASH_SIZE", 
    "_BorderVisual__getDashesParams", 
    "create", 
    "destroy", 
    "showState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.epic_sector_warning_component.BorderVisual._BorderVisual__getDashesParams

- Kind: method
- Signature: (self, edgeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.BorderVisual", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "edgeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/BorderVisual.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.BorderVisual.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.BorderVisual", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fromPos", 
      "toPos", 
      "currentEdgeState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/battleground/BorderVisual.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.BorderVisual.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.BorderVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/BorderVisual.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.BorderVisual.showState

- Kind: method
- Signature: (self, edgeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.BorderVisual", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "edgeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/BorderVisual.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### arena_component_system.epic_sector_warning_component.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### arena_component_system.epic_sector_warning_component.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### arena_component_system.epic_sector_warning_component.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.ClientArenaComponent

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

### arena_component_system.epic_sector_warning_component.ClientArenaComponent.addSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.ClientArenaComponent", 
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

### arena_component_system.epic_sector_warning_component.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.ClientArenaComponent", 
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

### arena_component_system.epic_sector_warning_component.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.ClientArenaComponent", 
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

### arena_component_system.epic_sector_warning_component.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.ClientArenaComponent", 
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

### arena_component_system.epic_sector_warning_component.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.ClientArenaComponent", 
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

### arena_component_system.epic_sector_warning_component.EPIC_BATTLE_TEAM_ID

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

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_EpicSectorWarningComponent__calcEdgeLine", 
    "_EpicSectorWarningComponent__getNodeGeometry", 
    "_EpicSectorWarningComponent__onAvatarReady", 
    "_EpicSectorWarningComponent__onPlayerInProtectionZone", 
    "_EpicSectorWarningComponent__onPlayerSectorGroupChanged", 
    "_EpicSectorWarningComponent__onProtectionZoneActive", 
    "_EpicSectorWarningComponent__onProtectionZoneAdded", 
    "_EpicSectorWarningComponent__onSectorAdded", 
    "_EpicSectorWarningComponent__onSectorGroupTransitionTimeChanged", 
    "_EpicSectorWarningComponent__onSectorGroupUpdated", 
    "_EpicSectorWarningComponent__showEdgeState", 
    "_EpicSectorWarningComponent__showWarning", 
    "_EpicSectorWarningComponent__startCountdownTimer", 
    "_EpicSectorWarningComponent__tick", 
    "_EpicSectorWarningComponent__updateProtectionZone", 
    "activate", 
    "deactivate", 
    "destroy", 
    "edges", 
    "getEdgeByID", 
    "getEdgeIdsByNodeId", 
    "protectionZones", 
    "warnings"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__calcEdgeLine

- Kind: method
- Signature: (self, nodeIdA, nodeIdB)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nodeIdA", 
      "nodeIdB"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__getNodeGeometry

- Kind: method
- Signature: (self, nodeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerInProtectionZone

- Kind: method
- Signature: (self, zoneId, isInZone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneId", 
      "isInZone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerSectorGroupChanged

- Kind: method
- Signature: (self, newNodeID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newNodeID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneActive

- Kind: method
- Signature: (self, zoneId, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneId", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneAdded

- Kind: method
- Signature: (self, zoneId, position, bound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "zoneId", 
      "position", 
      "bound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorAdded

- Kind: method
- Signature: (self, sector, sectorGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sector", 
      "sectorGroup"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupTransitionTimeChanged

- Kind: method
- Signature: (self, sectorGroupId, oldTime, newTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sectorGroupId", 
      "oldTime", 
      "newTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupUpdated

- Kind: method
- Signature: (self, groupId, state, center, bounds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "groupId", 
      "state", 
      "center", 
      "bounds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__showEdgeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "edgeId", 
      "edge", 
      "state", 
      "forceUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__showWarning

- Kind: method
- Signature: (self, fromNodeId, toNodeId, warningType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fromNodeId", 
      "toNodeId", 
      "warningType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__startCountdownTimer

- Kind: method
- Signature: (self, sectorGroupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorGroupId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__updateProtectionZone

- Kind: method
- Signature: (self, zoneId, isInZone, isZoneActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "zoneId", 
      "isInZone", 
      "isZoneActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.edges

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.getEdgeByID

- Kind: method
- Signature: (self, edgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "edgeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.getEdgeIdsByNodeId

- Kind: method
- Signature: (self, nodeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.protectionZones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.warnings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

### arena_component_system.epic_sector_warning_component.LOG_WARNING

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

### arena_component_system.epic_sector_warning_component.MAPPED_SECTOR_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BAD", 
    "GOOD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.epic_sector_warning_component.MAX_NUM_NODES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### arena_component_system.epic_sector_warning_component.SECTOR_EDGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DANGER", 
    "NONE", 
    "SAFE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### arena_component_system.epic_sector_warning_component.SECTOR_STATE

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

### arena_component_system.epic_sector_warning_component.SectorBorderVisualisation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TEAM_BORDER_DIRS", 
    "destroy", 
    "showProtectionZone", 
    "showSectorBorder"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.epic_sector_warning_component.SectorBorderVisualisation.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.SectorBorderVisualisation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.SectorBorderVisualisation.showProtectionZone

- Kind: method
- Signature: (self, zoneId, edgeState, owningTeam, protectionZones)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.SectorBorderVisualisation", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "zoneId", 
      "edgeState", 
      "owningTeam", 
      "protectionZones"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.SectorBorderVisualisation.showSectorBorder

- Kind: method
- Signature: (self, edgeId, edgeState, edges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.SectorBorderVisualisation", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "edgeId", 
      "edgeState", 
      "edges"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### arena_component_system.epic_sector_warning_component.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector2) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector2) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

### arena_component_system.epic_sector_warning_component.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

### arena_component_system.epic_sector_warning_component.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

### arena_component_system.epic_sector_warning_component.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector2) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector2, arg0: float) -> Vector2\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector2, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector2, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector2) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

### arena_component_system.epic_sector_warning_component.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

### arena_component_system.epic_sector_warning_component.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### arena_component_system.epic_sector_warning_component.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

### arena_component_system.epic_sector_warning_component.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

### arena_component_system.epic_sector_warning_component.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

### arena_component_system.epic_sector_warning_component.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

### arena_component_system.epic_sector_warning_component.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

### arena_component_system.epic_sector_warning_component.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

### arena_component_system.epic_sector_warning_component.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

### arena_component_system.epic_sector_warning_component.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

### arena_component_system.epic_sector_warning_component.WARNING_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BOMBING", 
    "NONE", 
    "PROTECTED", 
    "SAFE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.epic_sector_warning_component._ProtectionZoneSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.epic_sector_warning_component._SectorGroupEdge

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getEdgePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.epic_sector_warning_component._SectorGroupEdge.getEdgePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.epic_sector_warning_component._SectorGroupEdge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component._SectorGroupNode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.epic_sector_warning_component._SectorWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.epic_sector_warning_component.copysign

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

copysign(x, y)

Return x with the sign of y.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "copysign(x, y)\n\nReturn x with the sign of y.", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.decomposeEdgeId

- Kind: function
- Signature: (edgeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "edgeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.defaultdict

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

### arena_component_system.epic_sector_warning_component.g_playerEvents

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

### arena_component_system.epic_sector_warning_component.getArena

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/avatar_getter.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.getPlayerTeam

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/avatar_getter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### arena_component_system.epic_sector_warning_component.makeEdgeId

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/epic_sector_warning_component.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.epic_sector_warning_component.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.epic_sector_warning_component.viewitems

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

- arena_component_system.epic_sector_warning_component.AAD — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.AAD._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.AAD — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.AAD.getBoundingBoxSegmentByDirection (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.AAD — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.AAD.getBoundingBoxSegmentByDirection3D (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.AAD — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.AAD.toVector (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.BorderVisual — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.BorderVisual._BorderVisual__getDashesParams (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.BorderVisual — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.BorderVisual.create (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.BorderVisual — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.BorderVisual.destroy (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.BorderVisual — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.BorderVisual.showState (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.BorderVisual — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.CallbackDelayer.delayCallback (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.CallbackDelayer.destroy (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.CallbackDelayer.stopCallback (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.ClientArenaComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.EPIC_BATTLE_TEAM_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__calcEdgeLine (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__getNodeGeometry (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onAvatarReady (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerInProtectionZone (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerSectorGroupChanged (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneActive (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneAdded (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorAdded (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupTransitionTimeChanged (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupUpdated (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__showEdgeState (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__showWarning (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__startCountdownTimer (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__tick (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__updateProtectionZone (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.activate (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.deactivate (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.destroy (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.getEdgeByID (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.getEdgeIdsByNodeId (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.edges (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.protectionZones (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.warnings (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.MAPPED_SECTOR_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.SECTOR_EDGE_STATE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.SectorBorderVisualisation — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.SectorBorderVisualisation.destroy (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.SectorBorderVisualisation — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.SectorBorderVisualisation.showProtectionZone (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.SectorBorderVisualisation — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.SectorBorderVisualisation.showSectorBorder (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.SectorBorderVisualisation — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.angle (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.cross2D (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.distSqrTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.distTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.dot (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.flatDistSqrTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.flatDistTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.getVector (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.isFinite (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.list (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.normalise (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.scale (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.set (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.setPitchYaw (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.setVector (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.signedAngle (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector2.tuple (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.Vector2.isReference (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.Vector2.length (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.Vector2.lengthSquared (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.Vector2.x (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector2 — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.Vector2.y (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.angle (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.cross2D (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.distSqrTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.distTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.dot (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.flatDistSqrTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.flatDistTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.getVector (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.isFinite (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.isZero (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.list (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.normalise (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.scale (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.set (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.setPitchYaw (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.setVector (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.signedAngle (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_METHOD → arena_component_system.epic_sector_warning_component.Vector3.tuple (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.Vector3.isReference (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.Vector3.length (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.Vector3.lengthSquared (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.Vector3.pitch (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.Vector3.x (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.Vector3.y (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.Vector3.yaw (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 — DECLARES_PROPERTY → arena_component_system.epic_sector_warning_component.Vector3.z (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.WARNING_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component._ProtectionZoneSetting — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component._SectorGroupEdge — DECLARES_METHOD → arena_component_system.epic_sector_warning_component._SectorGroupEdge.getEdgePoints (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component._SectorGroupEdge — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component._SectorGroupNode — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component._SectorWarning — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- arena_component_system.epic_sector_warning_component — IMPORTS → BigWorld (Runtime module namespace reference)
- arena_component_system.epic_sector_warning_component — IMPORTS → Event (Runtime module namespace reference)
- arena_component_system.epic_sector_warning_component — IMPORTS → math (Runtime module namespace reference)
- arena_component_system.epic_sector_warning_component — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:24Z | runtime_introspection | Read-only REPL inventory: 124 symbols and 117 relationships.
