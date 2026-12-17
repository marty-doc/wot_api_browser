# gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds runtime API

- Module: gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:34Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "EQUIPMENT_STAGES", 
    "IBattleSessionProvider", 
    "SoundEvents", 
    "SoundGroups", 
    "SoundPlayer", 
    "SoundPlayersBattleController", 
    "StrongholdBattleSoundController", 
    "TankSoundObjectsIndexes", 
    "VEHICLE_VIEW_STATE", 
    "VehicleStateSoundPlayer", 
    "WWISE", 
    "_AOEZoneSoundPlayer", 
    "_EquipmentSoundPlayer", 
    "_InspireSoundPlayer", 
    "absolute_import", 
    "artefacts", 
    "dependency", 
    "random", 
    "typing", 
    "vehicles"
  ]
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer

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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.EQUIPMENT_STAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider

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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider", 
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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ARTILLERY_ENTER", 
    "ARTILLERY_EXIT", 
    "ARTILLERY_HIT_NPC", 
    "ARTILLERY_HIT_PC", 
    "EQUIPMENT_ACTIVATED", 
    "EQUIPMENT_PREPARING", 
    "EQUIPMENT_PREPARING_CANSELED", 
    "INSPIRE_END", 
    "INSPIRE_ENTER", 
    "INSPIRE_EXIT", 
    "INSPIRE_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_playSound2D", 
    "_subscribe", 
    "_unsubscribe", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer._playSound2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "checkAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SoundPlayersBattleController__destroyPlayers", 
    "_initializeSoundPlayers", 
    "_startPlayers", 
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController._initializeSoundPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController._startPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initializeSoundPlayers", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
  ]
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController._initializeSoundPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.TankSoundObjectsIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VEHICLE_VIEW_STATE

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

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "_sessionProvider", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._onSwitchViewPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "MAX_DELAY", 
    "MIN_DELAY", 
    "_AOEZoneSoundPlayer__findLongest", 
    "_AOEZoneSoundPlayer__play2DSound", 
    "_AOEZoneSoundPlayer__play3DVehicleSound", 
    "_AOEZoneSoundPlayer__playDamageReceivedSound", 
    "_AOEZoneSoundPlayer__stopDelayPeriod", 
    "_onVehicleStateUpdated", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__findLongest

- Kind: method
- Signature: (zones)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "zones"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__play2DSound

- Kind: method
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__play3DVehicleSound

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__playDamageReceivedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__stopDelayPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EquipmentSoundPlayer__onEquipmentUpdated", 
    "_EquipmentSoundPlayer__playSound", 
    "_EquipmentSoundPlayer__sessionProvider", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__onEquipmentUpdated

- Kind: method
- Signature: (self, _, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__playSound

- Kind: method
- Signature: (descrType, soundMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descrType", 
      "soundMap"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STOP_SOURCE_SOUND_DELAY", 
    "_InspireSoundPlayer__stopEvent", 
    "_onVehicleStateUpdated", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer._InspireSoundPlayer__stopEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.py", 
    "first_line": 107, 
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

- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.EQUIPMENT_STAGES — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController._initializeSoundPlayers (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController._startPlayers (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer._playSound2D (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer._subscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer._unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer.init (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController._initializeSoundPlayers (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.TankSoundObjectsIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._subscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__findLongest (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__play2DSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__play3DVehicleSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__playDamageReceivedSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__stopDelayPeriod (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__onEquipmentUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__playSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._subscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer._InspireSoundPlayer__stopEvent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds — IMPORTS → WWISE (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds — IMPORTS → items.artefacts (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds — IMPORTS → random (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:34Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 96 relationships.
