# gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:01Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "CallbackPauseManager", 
    "DeathCamEvent", 
    "DistanceMarkerData", 
    "IBattleSessionProvider", 
    "IViewComponentsCtrlListener", 
    "KillCamInfoMarkerType", 
    "KillCamSoundPlayer", 
    "WWISE", 
    "_DeathCamSound", 
    "_TRAJECTORY_PROGRESS_DELAY", 
    "absolute_import", 
    "avatar_getter", 
    "decimal_round", 
    "dependency", 
    "division"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackPauseManager__addDelayedCallback", 
    "_CallbackPauseManager__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "pauseCallbacks", 
    "resumeCallbacks", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager._CallbackPauseManager__addDelayedCallback

- Kind: method
- Signature: (self, delay, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delay", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager._CallbackPauseManager__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.delayCallback

- Kind: method
- Signature: (self, delay, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delay", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.pauseCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.resumeCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DeathCamEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BEFORE_SIMULATION", 
    "DEATH_CAM_HIDDEN", 
    "DEATH_CAM_SPECTATOR_MODE", 
    "DEATH_CAM_STATE", 
    "EventType", 
    "SIMULATION_EXCL_FADES", 
    "SIMULATION_INCL_FADES", 
    "State"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DistanceMarkerData(projectile, phaseDuration, impactPoint, isAttackerSpotted, mechanicsInfo)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "impactPoint", 
    "isAttackerSpotted", 
    "mechanicsInfo", 
    "phaseDuration", 
    "projectile"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DistanceMarkerData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DistanceMarkerData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.impactPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.isAttackerSpotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.mechanicsInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.phaseDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.projectile

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IViewComponentsCtrlListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "detachedFromCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IViewComponentsCtrlListener.detachedFromCtrl

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IViewComponentsCtrlListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamInfoMarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DISTANCE", 
    "GUN", 
    "HIDDEN", 
    "IMPACT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_KillCamSoundPlayer__isSimplifiedDC", 
    "_KillCamSoundPlayer__muteGameAudio", 
    "_KillCamSoundPlayer__onCamMovementStart", 
    "_KillCamSoundPlayer__onFollowTrajectoryEnd", 
    "_KillCamSoundPlayer__onKillCamInterrupted", 
    "_KillCamSoundPlayer__onKillCamModeEffectsPlaced", 
    "_KillCamSoundPlayer__onKillCamStateChange", 
    "_KillCamSoundPlayer__onMarkerDisplayChanged", 
    "_KillCamSoundPlayer__playBlackFadeIn", 
    "_KillCamSoundPlayer__playBlackFadeOut", 
    "_KillCamSoundPlayer__playSoundNotification", 
    "_KillCamSoundPlayer__resetRTPCTrajectoryProgress", 
    "_KillCamSoundPlayer__startTrajectoryProgress", 
    "_KillCamSoundPlayer__stopTrajectoryProgress", 
    "_KillCamSoundPlayer__trajectoryProgress", 
    "detachedFromCtrl", 
    "sessionProvider"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackPauseManager", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__isSimplifiedDC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__muteGameAudio

- Kind: method
- Signature: (self, mute)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mute"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onCamMovementStart

- Kind: method
- Signature: (self, configMovementDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "configMovementDuration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onFollowTrajectoryEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onKillCamInterrupted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onKillCamModeEffectsPlaced

- Kind: method
- Signature: (self, isSpotted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSpotted"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onKillCamStateChange

- Kind: method
- Signature: (self, killCamState, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "killCamState", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onMarkerDisplayChanged

- Kind: method
- Signature: (self, markerState, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerState", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__playBlackFadeIn

- Kind: method
- Signature: (self, leaveKillCam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leaveKillCam"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__playBlackFadeOut

- Kind: method
- Signature: (self, leaveKillCam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leaveKillCam"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__playSoundNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notificationName", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__resetRTPCTrajectoryProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__startTrajectoryProgress

- Kind: method
- Signature: (self, configMovementDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "configMovementDuration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__stopTrajectoryProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__trajectoryProgress

- Kind: method
- Signature: (self, configMovementDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "configMovementDuration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer.detachedFromCtrl

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player._DeathCamSound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "DC_AMBIENT_START", 
    "DC_AMBIENT_STOP", 
    "DC_MUTE_GAME_AUDIO", 
    "DC_SIMULATED_SCENE_ENTER", 
    "DC_SIMULATED_SCENE_EXIT", 
    "DC_TRAJECTORY_RAY", 
    "DC_TRANSITION_END", 
    "DC_TRANSITION_START", 
    "DC_UI_EXIT", 
    "DC_UI_MARKER", 
    "DC_UI_MARKER_SHOW_ADDITIONAL_INFO", 
    "DC_UI_MARKER_STATES", 
    "DC_UI_PAUSE_ENTER", 
    "DC_UI_PAUSE_EXIT", 
    "DC_WW_RTPC_ext_dc_trajectory_progress", 
    "DC_WW_STATE_GROUP", 
    "DC_WW_STATE_OFF", 
    "DC_WW_STATE_ON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player._TRAJECTORY_PROGRESS_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "number", 
      "precision", 
      "rounding"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "ROUND_HALF_UP"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 65, 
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

- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager._CallbackPauseManager__addDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager._CallbackPauseManager__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.pauseCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.resumeCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DeathCamEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.impactPoint (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.isAttackerSpotted (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.mechanicsInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.phaseDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.projectile (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IViewComponentsCtrlListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IViewComponentsCtrlListener.detachedFromCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IViewComponentsCtrlListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamInfoMarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__muteGameAudio (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onCamMovementStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onFollowTrajectoryEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onKillCamInterrupted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onKillCamModeEffectsPlaced (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onKillCamStateChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onMarkerDisplayChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__playBlackFadeIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__playBlackFadeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__playSoundNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__resetRTPCTrajectoryProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__startTrajectoryProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__stopTrajectoryProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__trajectoryProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer.detachedFromCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__isSimplifiedDC (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — INHERITS → gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer — INHERITS → helpers.CallbackDelayer.CallbackPauseManager (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player._DeathCamSound — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player — IMPORTS → WWISE (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:01Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 82 relationships.
