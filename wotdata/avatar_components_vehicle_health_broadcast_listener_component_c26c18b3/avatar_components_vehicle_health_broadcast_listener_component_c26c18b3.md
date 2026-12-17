# avatar_components.vehicle_health_broadcast_listener_component runtime API

- Module: avatar_components.vehicle_health_broadcast_listener_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:46Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### avatar_components.vehicle_health_broadcast_listener_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IBattleSessionProvider", 
    "VehicleHealthBroadcastListenerComponent", 
    "absolute_import", 
    "dependency"
  ]
}

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider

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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider", 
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

### avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "guiSessionProvider", 
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onVehicleHealthChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/vehicle_health_broadcast_listener_component.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/vehicle_health_broadcast_listener_component.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/vehicle_health_broadcast_listener_component.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/avatar_components/vehicle_health_broadcast_listener_component.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/vehicle_health_broadcast_listener_component.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onVehicleHealthChanged

- Kind: method
- Signature: (self, vehicleID, newHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID", 
      "attackReasonExtID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/vehicle_health_broadcast_listener_component.py", 
    "first_line": 25, 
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

- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.exit (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.start (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.stop (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.shared (Runtime property descriptor)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.handleKey (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onBecomePlayer (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onEnterWorld (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onLeaveWorld (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent — DECLARES_METHOD → avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onVehicleHealthChanged (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.vehicle_health_broadcast_listener_component — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:46Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 44 relationships.
