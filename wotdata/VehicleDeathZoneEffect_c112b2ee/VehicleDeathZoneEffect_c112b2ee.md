# VehicleDeathZoneEffect runtime API

- Module: VehicleDeathZoneEffect
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:29Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### VehicleDeathZoneEffect

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "BrTimerViewState", 
    "DEATH_ZONES", 
    "DeathZoneTimerViewState", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "VEHICLE_VIEW_STATE", 
    "VehicleDeathZoneEffect", 
    "ZONE_STATE", 
    "absolute_import", 
    "dependency"
  ]
}

### VehicleDeathZoneEffect.BrTimerViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DAMAGING", 
    "fromZone"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.TIMER_VIEW_STATE"
  ]
}

### VehicleDeathZoneEffect.BrTimerViewState.fromZone

- Kind: method
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.BrTimerViewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/battle_constants.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleDeathZoneEffect.DEATH_ZONES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "SECTOR_AIRSTRIKE", 
    "SECTOR_AIRSUPPORT", 
    "SECTOR_BOMBING", 
    "STATIC"
  ], 
  "bases": []
}

### VehicleDeathZoneEffect.DeathZoneTimerViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entered", 
    "finishTime", 
    "isCausingDamage", 
    "level", 
    "makeCloseAllState", 
    "makeCloseTimerState", 
    "needToCloseAll", 
    "needToCloseTimer", 
    "needToShow", 
    "totalTime", 
    "zoneID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleDeathZoneEffect.DeathZoneTimerViewState.makeCloseAllState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DeathZoneTimerViewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleDeathZoneEffect.DeathZoneTimerViewState.makeCloseTimerState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DeathZoneTimerViewState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "zoneID", 
      "isCausingDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleDeathZoneEffect.DeathZoneTimerViewState.needToCloseAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DeathZoneTimerViewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleDeathZoneEffect.DeathZoneTimerViewState.needToCloseTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DeathZoneTimerViewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleDeathZoneEffect.DeathZoneTimerViewState.needToShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DeathZoneTimerViewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleDeathZoneEffect.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### VehicleDeathZoneEffect.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleDeathZoneEffect.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

### VehicleDeathZoneEffect.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

### VehicleDeathZoneEffect.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleDeathZoneEffect.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

### VehicleDeathZoneEffect.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleDeathZoneEffect.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleDeathZoneEffect.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.DynamicScriptComponent"
}

### VehicleDeathZoneEffect.IBattleSessionProvider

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

### VehicleDeathZoneEffect.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider"
}

### VehicleDeathZoneEffect.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.IBattleSessionProvider", 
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

### VehicleDeathZoneEffect.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleDeathZoneEffect.VehicleDeathZoneEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onAvatarReady", 
    "getTotalTime", 
    "guiSessionProvider", 
    "onDamaged", 
    "set_state"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### VehicleDeathZoneEffect.VehicleDeathZoneEffect._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.VehicleDeathZoneEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleDeathZoneEffect.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleDeathZoneEffect.VehicleDeathZoneEffect.getTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.VehicleDeathZoneEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleDeathZoneEffect.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleDeathZoneEffect.VehicleDeathZoneEffect.onDamaged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.VehicleDeathZoneEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleDeathZoneEffect.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleDeathZoneEffect.VehicleDeathZoneEffect.set_state

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleDeathZoneEffect.VehicleDeathZoneEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/VehicleDeathZoneEffect.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleDeathZoneEffect.ZONE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CRITICAL", 
    "SAVE", 
    "WARNING"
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

- VehicleDeathZoneEffect.BrTimerViewState — DECLARES_METHOD → VehicleDeathZoneEffect.BrTimerViewState.fromZone (Runtime class dictionary)
- VehicleDeathZoneEffect.BrTimerViewState — INHERITS → gui.battle_control.battle_constants.TIMER_VIEW_STATE (Runtime class __bases__)
- VehicleDeathZoneEffect.DeathZoneTimerViewState — DECLARES_METHOD → VehicleDeathZoneEffect.DeathZoneTimerViewState.makeCloseAllState (Runtime class dictionary)
- VehicleDeathZoneEffect.DeathZoneTimerViewState — DECLARES_METHOD → VehicleDeathZoneEffect.DeathZoneTimerViewState.makeCloseTimerState (Runtime class dictionary)
- VehicleDeathZoneEffect.DeathZoneTimerViewState — DECLARES_METHOD → VehicleDeathZoneEffect.DeathZoneTimerViewState.needToCloseAll (Runtime class dictionary)
- VehicleDeathZoneEffect.DeathZoneTimerViewState — DECLARES_METHOD → VehicleDeathZoneEffect.DeathZoneTimerViewState.needToCloseTimer (Runtime class dictionary)
- VehicleDeathZoneEffect.DeathZoneTimerViewState — DECLARES_METHOD → VehicleDeathZoneEffect.DeathZoneTimerViewState.needToShow (Runtime class dictionary)
- VehicleDeathZoneEffect.DeathZoneTimerViewState — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_METHOD → VehicleDeathZoneEffect.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_METHOD → VehicleDeathZoneEffect.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_METHOD → VehicleDeathZoneEffect.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_METHOD → VehicleDeathZoneEffect.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_PROPERTY → VehicleDeathZoneEffect.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_PROPERTY → VehicleDeathZoneEffect.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_PROPERTY → VehicleDeathZoneEffect.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleDeathZoneEffect.DynamicScriptComponent — DECLARES_PROPERTY → VehicleDeathZoneEffect.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleDeathZoneEffect.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.exit (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.getCtx (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.start (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.stop (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_METHOD → VehicleDeathZoneEffect.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_PROPERTY → VehicleDeathZoneEffect.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_PROPERTY → VehicleDeathZoneEffect.IBattleSessionProvider.battleCache (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_PROPERTY → VehicleDeathZoneEffect.IBattleSessionProvider.dynamic (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_PROPERTY → VehicleDeathZoneEffect.IBattleSessionProvider.invitations (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_PROPERTY → VehicleDeathZoneEffect.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider — DECLARES_PROPERTY → VehicleDeathZoneEffect.IBattleSessionProvider.shared (Runtime property descriptor)
- VehicleDeathZoneEffect.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleDeathZoneEffect.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleDeathZoneEffect.VehicleDeathZoneEffect — DECLARES_METHOD → VehicleDeathZoneEffect.VehicleDeathZoneEffect._onAvatarReady (Runtime class dictionary)
- VehicleDeathZoneEffect.VehicleDeathZoneEffect — DECLARES_METHOD → VehicleDeathZoneEffect.VehicleDeathZoneEffect.getTotalTime (Runtime class dictionary)
- VehicleDeathZoneEffect.VehicleDeathZoneEffect — DECLARES_METHOD → VehicleDeathZoneEffect.VehicleDeathZoneEffect.onDamaged (Runtime class dictionary)
- VehicleDeathZoneEffect.VehicleDeathZoneEffect — DECLARES_METHOD → VehicleDeathZoneEffect.VehicleDeathZoneEffect.set_state (Runtime class dictionary)
- VehicleDeathZoneEffect.VehicleDeathZoneEffect — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleDeathZoneEffect.ZONE_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleDeathZoneEffect — IMPORTS → BigWorld (Runtime module namespace reference)
- VehicleDeathZoneEffect — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:29Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 62 relationships.
