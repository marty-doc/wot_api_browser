# LSArenaSoundComponent runtime API

- Module: LSArenaSoundComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:48Z
- Symbols: 143
- Resources: 0

## Runtime symbols

### LSArenaSoundComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BATTLE_FINISH", 
    "BATTLE_START", 
    "BOTS_SPAWN", 
    "BigWorld", 
    "ComponentsHolder", 
    "DifficultyState", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "INVALID_PHASE", 
    "LSArenaPhasesComponent", 
    "LSArenaSoundComponent", 
    "LSBattleMusic", 
    "LSConvoySounds", 
    "LSEquipmentPanelSounds", 
    "LSPersonalDeathZoneSounds", 
    "LSPostMortemSounds", 
    "LSStaticDeathZoneSounds", 
    "LSTeamFightVoiceovers", 
    "LSVoiceovers", 
    "SoundGroups", 
    "WWISE", 
    "_ARENA_SOUND_COMPONENTS", 
    "_LS_MODE_WORLD", 
    "_PHASE_END_WARNING_TIME_OFFSET", 
    "_PHASE_END_WARNING_TIME_OFFSET_DELTA", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "playSound"
  ]
}

### LSArenaSoundComponent.ARENA_PERIOD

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

### LSArenaSoundComponent.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### LSArenaSoundComponent.BATTLE_FINISH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### LSArenaSoundComponent.BATTLE_START

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### LSArenaSoundComponent.ComponentsHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addComponents", 
    "call", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSArenaSoundComponent.ComponentsHolder.addComponents

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.ComponentsHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.ComponentsHolder.call

- Kind: method
- Signature: (self, method, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.ComponentsHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### LSArenaSoundComponent.ComponentsHolder.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.ComponentsHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.ComponentsHolder.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.ComponentsHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.DifficultyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GROUP", 
    "VALUE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### LSArenaSoundComponent.DynamicScriptComponent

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

### LSArenaSoundComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent", 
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

### LSArenaSoundComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

### LSArenaSoundComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

### LSArenaSoundComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent", 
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

### LSArenaSoundComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

### LSArenaSoundComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent", 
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

### LSArenaSoundComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent", 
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

### LSArenaSoundComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

### LSArenaSoundComponent.IBattleSessionProvider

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

### LSArenaSoundComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider", 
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

### LSArenaSoundComponent.INVALID_PHASE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### LSArenaSoundComponent.LSArenaPhasesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSArenaSoundComponent.LSArenaPhasesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaPhasesComponent._onBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaPhasesComponent._setupEnvironment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInstant"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaPhasesComponent.cleanBCMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaPhasesComponent.getInstance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaPhasesComponent.hideVehicleOnMinimap

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaPhasesComponent.isLastPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaPhasesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaPhasesComponent.set_activeEnvironment

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaPhasesComponent.set_activePhase

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaPhasesComponent.set_timeLeft

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaPhasesComponent.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaSoundComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_onArenaPeriodChaned", 
    "_onAvatarReady", 
    "_onPhaseChanged", 
    "_onPhaseTimeChanged", 
    "_sessionProvider", 
    "_setPhaseStates", 
    "lsBattleGuiCtrl", 
    "onBotCreated", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSArenaSoundComponent.LSArenaSoundComponent._onArenaPeriodChaned

- Kind: method
- Signature: (self, period, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaSoundComponent.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaSoundComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaSoundComponent.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaSoundComponent._onPhaseChanged

- Kind: method
- Signature: (self, arenaPhases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaPhases"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaSoundComponent.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaSoundComponent._onPhaseTimeChanged

- Kind: method
- Signature: (self, timeLeft, _, lastPhase, isTimerAlarmEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "_", 
      "lastPhase", 
      "isTimerAlarmEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaSoundComponent.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaSoundComponent._setPhaseStates

- Kind: method
- Signature: (self, activePhase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "activePhase"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaSoundComponent.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaSoundComponent.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

### LSArenaSoundComponent.LSArenaSoundComponent.onBotCreated

- Kind: method
- Signature: (self, vehicleType, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleType", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaSoundComponent.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSArenaSoundComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSArenaSoundComponent.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSBattleMusic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_changeMusicByEnemiesInfo", 
    "_onEnemiesInfoChanged", 
    "_playMusic", 
    "onAvatarReady", 
    "onDestroy", 
    "onPhaseChanged"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSBattleMusic._changeMusicByEnemiesInfo

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSBattleMusic._onEnemiesInfoChanged

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSBattleMusic._playMusic

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSBattleMusic.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSBattleMusic.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSBattleMusic.onPhaseChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSConvoySounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CONVOY_PROGRESS_FINISH_VALUE", 
    "CONVOY_PROGRESS_START_VALUE", 
    "_onConvoyDistanceIndicatorChanged", 
    "_onConvoyStatusChanged", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSConvoySounds._onConvoyDistanceIndicatorChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSConvoySounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSConvoySounds._onConvoyStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSConvoySounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSConvoySounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSConvoySounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSConvoySounds.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSConvoySounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVE_EQUIPMENT_STAGES", 
    "_checkEquipmentState", 
    "_clearCB", 
    "_getPlayerVehicleSoulsContainer", 
    "_isAbilityReady", 
    "_isEmptySlot", 
    "_isLSEquipment", 
    "_isPlayerAlive", 
    "_onEquipmentUpdated", 
    "_onHandleEquipmentPressed", 
    "_onSoulsChanged", 
    "_onVehicleStateUpdated", 
    "_play", 
    "_playOnNextTick", 
    "_updateAbilities", 
    "onAvatarReady", 
    "onDestroy", 
    "vehicle"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._checkEquipmentState

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._clearCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._getPlayerVehicleSoulsContainer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._isAbilityReady

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._isEmptySlot

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._isLSEquipment

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._isPlayerAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._onEquipmentUpdated

- Kind: method
- Signature: (self, _, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._onHandleEquipmentPressed

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._onSoulsChanged

- Kind: method
- Signature: (self, newCount, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newCount", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._play

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._playOnNextTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._updateAbilities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSEquipmentPanelSounds.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSPersonalDeathZoneSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_onPlayerEnteredDeathZone", 
    "_onPlayerLeftDeathZone", 
    "_personalDeathZonesCtrl", 
    "onAvatarReady", 
    "onDestroy", 
    "sessionProvider"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSPersonalDeathZoneSounds._onPlayerEnteredDeathZone

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPersonalDeathZoneSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSPersonalDeathZoneSounds._onPlayerLeftDeathZone

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPersonalDeathZoneSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSPersonalDeathZoneSounds._personalDeathZonesCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.LSPersonalDeathZoneSounds"
}

### LSArenaSoundComponent.LSPersonalDeathZoneSounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPersonalDeathZoneSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSPersonalDeathZoneSounds.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPersonalDeathZoneSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSPostMortemSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_onPostMortemSwitched", 
    "_onVehicleRespawned", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSPostMortemSounds._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPostMortemSounds", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSPostMortemSounds._onVehicleRespawned

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPostMortemSounds", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSPostMortemSounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPostMortemSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSPostMortemSounds.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPostMortemSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSStaticDeathZoneSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onVehicleReceiveDamageByDeathZone", 
    "_onVehicleStateUpdated", 
    "onAvatarReady", 
    "onDestroy", 
    "sessionProvider"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSStaticDeathZoneSounds._onVehicleReceiveDamageByDeathZone

- Kind: method
- Signature: (self, zoneId, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSStaticDeathZoneSounds", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneId", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSStaticDeathZoneSounds._onVehicleStateUpdated

- Kind: method
- Signature: (self, stateID, deathZoneState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSStaticDeathZoneSounds", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "deathZoneState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSStaticDeathZoneSounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSStaticDeathZoneSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSStaticDeathZoneSounds.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSStaticDeathZoneSounds", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSTeamFightVoiceovers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAlliesAliveCount", 
    "_onArenaVehicleKilled", 
    "arenaDP", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSTeamFightVoiceovers._getAlliesAliveCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSTeamFightVoiceovers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSTeamFightVoiceovers._onArenaVehicleKilled

- Kind: method
- Signature: (self, vehicleID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSTeamFightVoiceovers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSTeamFightVoiceovers.arenaDP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.LSTeamFightVoiceovers"
}

### LSArenaSoundComponent.LSTeamFightVoiceovers.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSTeamFightVoiceovers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSTeamFightVoiceovers.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSTeamFightVoiceovers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSVoiceovers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_onArenaPeriodChaned", 
    "_onEnemiesInfoChanged", 
    "onAvatarReady", 
    "onDestroy", 
    "onPhaseChanged", 
    "oneMinuteLeft"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSVoiceovers._onArenaPeriodChaned

- Kind: method
- Signature: (self, period, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSVoiceovers._onEnemiesInfoChanged

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSVoiceovers.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSVoiceovers.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSVoiceovers.onPhaseChanged

- Kind: method
- Signature: (self, activePhase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "activePhase"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent.LSVoiceovers.oneMinuteLeft

- Kind: method
- Signature: (self, lastPhase, isInDelta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "lastPhase", 
      "isInDelta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/arena_components.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSArenaSoundComponent._LS_MODE_WORLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### LSArenaSoundComponent._PHASE_END_WARNING_TIME_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### LSArenaSoundComponent._PHASE_END_WARNING_TIME_OFFSET_DELTA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### LSArenaSoundComponent.g_playerEvents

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

### LSArenaSoundComponent.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 10, 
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

- LSArenaSoundComponent.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- LSArenaSoundComponent.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- LSArenaSoundComponent.ComponentsHolder — DECLARES_METHOD → LSArenaSoundComponent.ComponentsHolder.addComponents (Runtime class dictionary)
- LSArenaSoundComponent.ComponentsHolder — DECLARES_METHOD → LSArenaSoundComponent.ComponentsHolder.call (Runtime class dictionary)
- LSArenaSoundComponent.ComponentsHolder — DECLARES_METHOD → LSArenaSoundComponent.ComponentsHolder.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.ComponentsHolder — DECLARES_METHOD → LSArenaSoundComponent.ComponentsHolder.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.ComponentsHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- LSArenaSoundComponent.DifficultyState — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaSoundComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaSoundComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaSoundComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaSoundComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaSoundComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaSoundComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaSoundComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaSoundComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSArenaSoundComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSArenaSoundComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSArenaSoundComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSArenaSoundComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSArenaSoundComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSArenaSoundComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSArenaSoundComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaSoundComponent._onArenaPeriodChaned (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaSoundComponent._onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaSoundComponent._onPhaseChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaSoundComponent._onPhaseTimeChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaSoundComponent._setPhaseStates (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaSoundComponent.onBotCreated (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaSoundComponent.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_PROPERTY → LSArenaSoundComponent.LSArenaSoundComponent.lsBattleGuiCtrl (Runtime property descriptor)
- LSArenaSoundComponent.LSArenaSoundComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSArenaSoundComponent.LSBattleMusic — DECLARES_METHOD → LSArenaSoundComponent.LSBattleMusic._changeMusicByEnemiesInfo (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic — DECLARES_METHOD → LSArenaSoundComponent.LSBattleMusic._onEnemiesInfoChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic — DECLARES_METHOD → LSArenaSoundComponent.LSBattleMusic._playMusic (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic — DECLARES_METHOD → LSArenaSoundComponent.LSBattleMusic.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic — DECLARES_METHOD → LSArenaSoundComponent.LSBattleMusic.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic — DECLARES_METHOD → LSArenaSoundComponent.LSBattleMusic.onPhaseChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSConvoySounds — DECLARES_METHOD → LSArenaSoundComponent.LSConvoySounds._onConvoyDistanceIndicatorChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSConvoySounds — DECLARES_METHOD → LSArenaSoundComponent.LSConvoySounds._onConvoyStatusChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSConvoySounds — DECLARES_METHOD → LSArenaSoundComponent.LSConvoySounds.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSConvoySounds — DECLARES_METHOD → LSArenaSoundComponent.LSConvoySounds.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSConvoySounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._checkEquipmentState (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._clearCB (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._getPlayerVehicleSoulsContainer (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._isAbilityReady (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._isEmptySlot (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._isLSEquipment (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._isPlayerAlive (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._onEquipmentUpdated (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._onHandleEquipmentPressed (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._onSoulsChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._onVehicleStateUpdated (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._play (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._playOnNextTick (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._updateAbilities (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_PROPERTY → LSArenaSoundComponent.LSEquipmentPanelSounds.vehicle (Runtime property descriptor)
- LSArenaSoundComponent.LSEquipmentPanelSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPersonalDeathZoneSounds._onPlayerEnteredDeathZone (Runtime class dictionary)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPersonalDeathZoneSounds._onPlayerLeftDeathZone (Runtime class dictionary)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPersonalDeathZoneSounds.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPersonalDeathZoneSounds.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds — DECLARES_PROPERTY → LSArenaSoundComponent.LSPersonalDeathZoneSounds._personalDeathZonesCtrl (Runtime property descriptor)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSPostMortemSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPostMortemSounds._onPostMortemSwitched (Runtime class dictionary)
- LSArenaSoundComponent.LSPostMortemSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPostMortemSounds._onVehicleRespawned (Runtime class dictionary)
- LSArenaSoundComponent.LSPostMortemSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPostMortemSounds.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSPostMortemSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPostMortemSounds.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSPostMortemSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSStaticDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSStaticDeathZoneSounds._onVehicleReceiveDamageByDeathZone (Runtime class dictionary)
- LSArenaSoundComponent.LSStaticDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSStaticDeathZoneSounds._onVehicleStateUpdated (Runtime class dictionary)
- LSArenaSoundComponent.LSStaticDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSStaticDeathZoneSounds.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSStaticDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSStaticDeathZoneSounds.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSStaticDeathZoneSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSTeamFightVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSTeamFightVoiceovers._getAlliesAliveCount (Runtime class dictionary)
- LSArenaSoundComponent.LSTeamFightVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSTeamFightVoiceovers._onArenaVehicleKilled (Runtime class dictionary)
- LSArenaSoundComponent.LSTeamFightVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSTeamFightVoiceovers.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSTeamFightVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSTeamFightVoiceovers.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSTeamFightVoiceovers — DECLARES_PROPERTY → LSArenaSoundComponent.LSTeamFightVoiceovers.arenaDP (Runtime property descriptor)
- LSArenaSoundComponent.LSTeamFightVoiceovers — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSVoiceovers._onArenaPeriodChaned (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSVoiceovers._onEnemiesInfoChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSVoiceovers.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSVoiceovers.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSVoiceovers.onPhaseChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSVoiceovers.oneMinuteLeft (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- LSArenaSoundComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- LSArenaSoundComponent — IMPORTS → SoundGroups (Runtime module namespace reference)
- LSArenaSoundComponent — IMPORTS → WWISE (Runtime module namespace reference)
- LSArenaSoundComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:48Z | runtime_introspection | Read-only REPL inventory: 143 symbols and 139 relationships.
