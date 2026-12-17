# StaticDeathZone runtime API

- Module: StaticDeathZone
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:51Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### StaticDeathZone

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "DEATH_ZONE_MASK_PATTERN", 
    "DeathZoneMarkerHandler", 
    "Event", 
    "IBattleSessionProvider", 
    "LOG_DEBUG_DEV", 
    "LimitedVisibilityEntity", 
    "Math", 
    "StaticDeathZone", 
    "_TIME_TO_STOP_FIRE_ON_LEAVE_ZONE", 
    "absolute_import", 
    "dependency", 
    "functools", 
    "g_playerEvents", 
    "nextTick", 
    "random", 
    "vehicles"
  ]
}

### StaticDeathZone.DEATH_ZONE_MASK_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### StaticDeathZone.DeathZoneMarkerHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "SEARCH_RADIUS_EXTENSION", 
    "_tickUpdate", 
    "destroy", 
    "getBorderModel", 
    "onVehicleEnteredZone", 
    "onVehicleLeftZone", 
    "sessionProvider", 
    "setVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### StaticDeathZone.DeathZoneMarkerHandler._tickUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.DeathZoneMarkerHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.DeathZoneMarkerHandler.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.DeathZoneMarkerHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.DeathZoneMarkerHandler.getBorderModel

- Kind: method
- Signature: (self, borderID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.DeathZoneMarkerHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "borderID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.DeathZoneMarkerHandler.onVehicleEnteredZone

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.DeathZoneMarkerHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.DeathZoneMarkerHandler.onVehicleLeftZone

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.DeathZoneMarkerHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.DeathZoneMarkerHandler.setVisible

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.DeathZoneMarkerHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.IBattleSessionProvider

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

### StaticDeathZone.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

### StaticDeathZone.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

### StaticDeathZone.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

### StaticDeathZone.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

### StaticDeathZone.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

### StaticDeathZone.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

### StaticDeathZone.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.IBattleSessionProvider", 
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

### StaticDeathZone.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### StaticDeathZone.LimitedVisibilityEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "EmptyEntity.EmptyEntity"
  ]
}

### StaticDeathZone.StaticDeathZone

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_StaticDeathZone__setCallbackOnLeaveDeathZone", 
    "_createMarker", 
    "_getVehicleUnderFire", 
    "_onAvatarReady", 
    "_onAvatarVehicleChanged", 
    "_onLeaveDeathZone", 
    "_playDamageEffect", 
    "_removeMarker", 
    "_updateVehicleUnderFire", 
    "getClosestPoint", 
    "isAvatarReady", 
    "masks", 
    "onActiveChanged", 
    "onDamage", 
    "onDeathZoneDamage", 
    "onDeathZoneNotification", 
    "onDynamicComponentCreated", 
    "onEnterWorld", 
    "onEntityEnteredInZone", 
    "onEntityLeftZone", 
    "onLeaveWorld", 
    "onVehicleEntered", 
    "onVehicleLeft", 
    "sessionProvider", 
    "set_isActive", 
    "visual"
  ], 
  "bases": [
    "LimitedVisibilityEntity.LimitedVisibilityEntity"
  ]
}

### StaticDeathZone.StaticDeathZone._StaticDeathZone__setCallbackOnLeaveDeathZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone._createMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone._getVehicleUnderFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone._onAvatarVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone._onLeaveDeathZone

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone._playDamageEffect

- Kind: method
- Signature: (self, vehicleId, vfx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "vfx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone._removeMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone._updateVehicleUnderFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone.getClosestPoint

- Kind: method
- Signature: (self, pos, searchRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "searchRadius"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone.isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

### StaticDeathZone.StaticDeathZone.masks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

### StaticDeathZone.StaticDeathZone.onActiveChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

### StaticDeathZone.StaticDeathZone.onDeathZoneDamage

- Kind: method
- Signature: (self, vehicleId, vfx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "vfx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone.onDeathZoneNotification

- Kind: method
- Signature: (self, show, entityID, timeToStrike, waveDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "show", 
      "entityID", 
      "timeToStrike", 
      "waveDuration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone.onEntityEnteredInZone

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone.onEntityLeftZone

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone.set_isActive

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StaticDeathZone.StaticDeathZone", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/StaticDeathZone.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### StaticDeathZone.StaticDeathZone.visual

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

### StaticDeathZone._TIME_TO_STOP_FIRE_ON_LEAVE_ZONE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### StaticDeathZone.g_playerEvents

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

### StaticDeathZone.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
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

- StaticDeathZone.DeathZoneMarkerHandler — DECLARES_METHOD → StaticDeathZone.DeathZoneMarkerHandler._tickUpdate (Runtime class dictionary)
- StaticDeathZone.DeathZoneMarkerHandler — DECLARES_METHOD → StaticDeathZone.DeathZoneMarkerHandler.destroy (Runtime class dictionary)
- StaticDeathZone.DeathZoneMarkerHandler — DECLARES_METHOD → StaticDeathZone.DeathZoneMarkerHandler.getBorderModel (Runtime class dictionary)
- StaticDeathZone.DeathZoneMarkerHandler — DECLARES_METHOD → StaticDeathZone.DeathZoneMarkerHandler.onVehicleEnteredZone (Runtime class dictionary)
- StaticDeathZone.DeathZoneMarkerHandler — DECLARES_METHOD → StaticDeathZone.DeathZoneMarkerHandler.onVehicleLeftZone (Runtime class dictionary)
- StaticDeathZone.DeathZoneMarkerHandler — DECLARES_METHOD → StaticDeathZone.DeathZoneMarkerHandler.setVisible (Runtime class dictionary)
- StaticDeathZone.DeathZoneMarkerHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.exit (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.getCtx (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.start (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.stop (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_METHOD → StaticDeathZone.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider — DECLARES_PROPERTY → StaticDeathZone.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- StaticDeathZone.IBattleSessionProvider — DECLARES_PROPERTY → StaticDeathZone.IBattleSessionProvider.battleCache (Runtime property descriptor)
- StaticDeathZone.IBattleSessionProvider — DECLARES_PROPERTY → StaticDeathZone.IBattleSessionProvider.dynamic (Runtime property descriptor)
- StaticDeathZone.IBattleSessionProvider — DECLARES_PROPERTY → StaticDeathZone.IBattleSessionProvider.invitations (Runtime property descriptor)
- StaticDeathZone.IBattleSessionProvider — DECLARES_PROPERTY → StaticDeathZone.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- StaticDeathZone.IBattleSessionProvider — DECLARES_PROPERTY → StaticDeathZone.IBattleSessionProvider.shared (Runtime property descriptor)
- StaticDeathZone.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- StaticDeathZone.LimitedVisibilityEntity — INHERITS → EmptyEntity.EmptyEntity (Runtime class __bases__)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone._StaticDeathZone__setCallbackOnLeaveDeathZone (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone._createMarker (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone._getVehicleUnderFire (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone._onAvatarReady (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone._onAvatarVehicleChanged (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone._onLeaveDeathZone (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone._playDamageEffect (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone._removeMarker (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone._updateVehicleUnderFire (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone.getClosestPoint (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone.onDeathZoneDamage (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone.onDeathZoneNotification (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone.onDynamicComponentCreated (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone.onEnterWorld (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone.onEntityEnteredInZone (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone.onEntityLeftZone (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone.onLeaveWorld (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_METHOD → StaticDeathZone.StaticDeathZone.set_isActive (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone — DECLARES_PROPERTY → StaticDeathZone.StaticDeathZone.isAvatarReady (Runtime property descriptor)
- StaticDeathZone.StaticDeathZone — DECLARES_PROPERTY → StaticDeathZone.StaticDeathZone.masks (Runtime property descriptor)
- StaticDeathZone.StaticDeathZone — DECLARES_PROPERTY → StaticDeathZone.StaticDeathZone.onActiveChanged (Runtime property descriptor)
- StaticDeathZone.StaticDeathZone — DECLARES_PROPERTY → StaticDeathZone.StaticDeathZone.visual (Runtime property descriptor)
- StaticDeathZone.StaticDeathZone — INHERITS → LimitedVisibilityEntity.LimitedVisibilityEntity (Runtime class __bases__)
- StaticDeathZone — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- StaticDeathZone — IMPORTS → BigWorld (Runtime module namespace reference)
- StaticDeathZone — IMPORTS → Event (Runtime module namespace reference)
- StaticDeathZone — IMPORTS → Math (Runtime module namespace reference)
- StaticDeathZone — IMPORTS → functools (Runtime module namespace reference)
- StaticDeathZone — IMPORTS → helpers.dependency (Runtime module namespace reference)
- StaticDeathZone — IMPORTS → items.vehicles (Runtime module namespace reference)
- StaticDeathZone — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:51Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 75 relationships.
