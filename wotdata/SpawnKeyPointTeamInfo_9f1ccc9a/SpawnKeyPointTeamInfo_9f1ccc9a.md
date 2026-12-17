# SpawnKeyPointTeamInfo runtime API

- Module: SpawnKeyPointTeamInfo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:42Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### SpawnKeyPointTeamInfo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ArcadeControlMode", 
    "BigWorld", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "SpawnKeyPointTeamInfo", 
    "SpawnKeyPointTeamInfoBase", 
    "absolute_import", 
    "dependency", 
    "nextTick"
  ]
}

### SpawnKeyPointTeamInfo.ArcadeControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ArcadeControlMode__activateAlternateMode", 
    "_ArcadeControlMode__getSpgAlternativeMode", 
    "_ArcadeControlMode__multiGunCollisions", 
    "_ArcadeControlMode__settingsCore", 
    "_setupCamera", 
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "onChangeControlModeByScroll", 
    "onMinimapClicked", 
    "postmortemCamParams", 
    "setForcedGuiControlMode", 
    "updateTargetedEnemiesForGuns"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._GunControlMode"
  ]
}

### SpawnKeyPointTeamInfo.ArcadeControlMode._ArcadeControlMode__activateAlternateMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "bByScroll"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.ArcadeControlMode._setupCamera

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDown"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.onChangeControlModeByScroll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worldPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.postmortemCamParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.updateTargetedEnemiesForGuns

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.DynamicScriptComponent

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

### SpawnKeyPointTeamInfo.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent", 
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

### SpawnKeyPointTeamInfo.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

### SpawnKeyPointTeamInfo.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

### SpawnKeyPointTeamInfo.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent", 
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

### SpawnKeyPointTeamInfo.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

### SpawnKeyPointTeamInfo.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent", 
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

### SpawnKeyPointTeamInfo.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent", 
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

### SpawnKeyPointTeamInfo.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider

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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider", 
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

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SpawnKeyPointTeamInfo__onCloseChooseSpawnKeyPointsWindow", 
    "_SpawnKeyPointTeamInfo__onReceiveTeamSpawnKeyPoints", 
    "_avatar", 
    "_onAvatarReady", 
    "guiSessionProvider", 
    "onDestroy", 
    "set_spawnKeyPointsCloseTime"
  ], 
  "bases": [
    "battle_royale_client_common.SpawnKeyPointTeamInfoBase.SpawnKeyPointTeamInfoBase", 
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._SpawnKeyPointTeamInfo__onCloseChooseSpawnKeyPointsWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/SpawnKeyPointTeamInfo.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._SpawnKeyPointTeamInfo__onReceiveTeamSpawnKeyPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/SpawnKeyPointTeamInfo.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._avatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/SpawnKeyPointTeamInfo.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/SpawnKeyPointTeamInfo.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/SpawnKeyPointTeamInfo.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo.set_spawnKeyPointsCloseTime

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/SpawnKeyPointTeamInfo.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_avatar", 
    "_doLog", 
    "isVehiclePlaced", 
    "onDestroy", 
    "placed", 
    "set_availableSpawnKeyPoints", 
    "set_spawnKeyPointsCloseTime", 
    "set_teamSpawnKeyPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase._avatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_client_common/SpawnKeyPointTeamInfoBase.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase._doLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_client_common/SpawnKeyPointTeamInfoBase.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.isVehiclePlaced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_client_common/SpawnKeyPointTeamInfoBase.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_client_common/SpawnKeyPointTeamInfoBase.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.placed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_availableSpawnKeyPoints

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_client_common/SpawnKeyPointTeamInfoBase.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_spawnKeyPointsCloseTime

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_client_common/SpawnKeyPointTeamInfoBase.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_teamSpawnKeyPoints

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/common/battle_royale_client_common/SpawnKeyPointTeamInfoBase.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SpawnKeyPointTeamInfo.nextTick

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

- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode._ArcadeControlMode__activateAlternateMode (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode._setupCamera (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.create (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.destroy (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.enable (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.handleMouseEvent (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.onMinimapClicked (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.setForcedGuiControlMode (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.ArcadeControlMode.postmortemCamParams (Runtime property descriptor)
- SpawnKeyPointTeamInfo.ArcadeControlMode — INHERITS → AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_METHOD → SpawnKeyPointTeamInfo.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_METHOD → SpawnKeyPointTeamInfo.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_METHOD → SpawnKeyPointTeamInfo.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_METHOD → SpawnKeyPointTeamInfo.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.DynamicScriptComponent._isValid (Runtime property descriptor)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.DynamicScriptComponent.keyName (Runtime property descriptor)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.exit (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.getCtx (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.start (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.stop (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.IBattleSessionProvider.battleCache (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.IBattleSessionProvider.dynamic (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.IBattleSessionProvider.invitations (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.IBattleSessionProvider.shared (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase._avatar (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase._doLog (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.isVehiclePlaced (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.onDestroy (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_availableSpawnKeyPoints (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_spawnKeyPointsCloseTime (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_teamSpawnKeyPoints (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.placed (Runtime property descriptor)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — INHERITS → __builtin__.object (Runtime class __bases__)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._SpawnKeyPointTeamInfo__onCloseChooseSpawnKeyPointsWindow (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._SpawnKeyPointTeamInfo__onReceiveTeamSpawnKeyPoints (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._avatar (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._onAvatarReady (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo.onDestroy (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo.set_spawnKeyPointsCloseTime (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — INHERITS → battle_royale_client_common.SpawnKeyPointTeamInfoBase.SpawnKeyPointTeamInfoBase (Runtime class __bases__)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SpawnKeyPointTeamInfo — IMPORTS → BigWorld (Runtime module namespace reference)
- SpawnKeyPointTeamInfo — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:42Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 79 relationships.
