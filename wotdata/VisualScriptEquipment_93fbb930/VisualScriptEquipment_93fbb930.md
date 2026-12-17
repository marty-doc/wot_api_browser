# VisualScriptEquipment runtime API

- Module: VisualScriptEquipment
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:17Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### VisualScriptEquipment

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ASPECT", 
    "AbilityContextClient", 
    "BigWorld", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "STAGES", 
    "VisualScriptEquipment", 
    "absolute_import", 
    "dependency", 
    "getVisualScriptEquipmentState", 
    "vehicles"
  ]
}

### VisualScriptEquipment.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VisualScriptEquipment.AbilityContextClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "active", 
    "canActive", 
    "cleanup", 
    "cooldown", 
    "deploying", 
    "exhausted", 
    "getEquipmentName", 
    "interrupted", 
    "notrunning", 
    "onSetErrorState", 
    "preparing", 
    "ready", 
    "setCanActivate", 
    "setErrorKey", 
    "startupCooldown", 
    "unavailable"
  ], 
  "bases": [
    "visual_script_client.contexts.vehicle_context.VehicleContextClient"
  ]
}

### VisualScriptEquipment.AbilityContextClient.active

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VisualScriptEquipment.AbilityContextClient.canActive

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VisualScriptEquipment.AbilityContextClient.cleanup

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VisualScriptEquipment.AbilityContextClient.cooldown

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VisualScriptEquipment.AbilityContextClient.deploying

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VisualScriptEquipment.AbilityContextClient.exhausted

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VisualScriptEquipment.AbilityContextClient.getEquipmentName

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VisualScriptEquipment.AbilityContextClient.interrupted

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VisualScriptEquipment.AbilityContextClient.notrunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/contexts/ability_context.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipment.AbilityContextClient.onSetErrorState

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VisualScriptEquipment.AbilityContextClient.preparing

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VisualScriptEquipment.AbilityContextClient.ready

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VisualScriptEquipment.AbilityContextClient.setCanActivate

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VisualScriptEquipment.AbilityContextClient.setErrorKey

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VisualScriptEquipment.AbilityContextClient.startupCooldown

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VisualScriptEquipment.AbilityContextClient.unavailable

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### VisualScriptEquipment.DynamicScriptComponent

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

### VisualScriptEquipment.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.DynamicScriptComponent", 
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

### VisualScriptEquipment.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VisualScriptEquipment.DynamicScriptComponent"
}

### VisualScriptEquipment.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VisualScriptEquipment.DynamicScriptComponent"
}

### VisualScriptEquipment.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.DynamicScriptComponent", 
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

### VisualScriptEquipment.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VisualScriptEquipment.DynamicScriptComponent"
}

### VisualScriptEquipment.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.DynamicScriptComponent", 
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

### VisualScriptEquipment.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.DynamicScriptComponent", 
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

### VisualScriptEquipment.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VisualScriptEquipment.DynamicScriptComponent"
}

### VisualScriptEquipment.IBattleSessionProvider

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

### VisualScriptEquipment.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider"
}

### VisualScriptEquipment.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider"
}

### VisualScriptEquipment.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider"
}

### VisualScriptEquipment.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider"
}

### VisualScriptEquipment.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider"
}

### VisualScriptEquipment.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider"
}

### VisualScriptEquipment.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.IBattleSessionProvider", 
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

### VisualScriptEquipment.STAGES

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

### VisualScriptEquipment.STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.STAGES", 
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

### VisualScriptEquipment.VisualScriptEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_VisualScriptEquipment__sessionProvider", 
    "_VisualScriptEquipment__update", 
    "_onAvatarReady", 
    "canActivate", 
    "onDestroy", 
    "set_equipmentState", 
    "set_errorState", 
    "update"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### VisualScriptEquipment.VisualScriptEquipment._VisualScriptEquipment__update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.VisualScriptEquipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VisualScriptEquipment.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipment.VisualScriptEquipment._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.VisualScriptEquipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VisualScriptEquipment.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipment.VisualScriptEquipment.canActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.VisualScriptEquipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VisualScriptEquipment.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipment.VisualScriptEquipment.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.VisualScriptEquipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VisualScriptEquipment.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipment.VisualScriptEquipment.set_equipmentState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.VisualScriptEquipment", 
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
    "filename": "scripts/client/VisualScriptEquipment.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipment.VisualScriptEquipment.set_errorState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.VisualScriptEquipment", 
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
    "filename": "scripts/client/VisualScriptEquipment.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipment.VisualScriptEquipment.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipment.VisualScriptEquipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VisualScriptEquipment.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipment.getVisualScriptEquipmentState

- Kind: function
- Signature: (fixedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fixedDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/fixed_dict.py", 
    "first_line": 68, 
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

- VisualScriptEquipment.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.active (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.canActive (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.cleanup (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.cooldown (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.deploying (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.exhausted (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.getEquipmentName (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.interrupted (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.notrunning (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.onSetErrorState (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.preparing (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.ready (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.setCanActivate (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.setErrorKey (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.startupCooldown (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — DECLARES_METHOD → VisualScriptEquipment.AbilityContextClient.unavailable (Runtime class dictionary)
- VisualScriptEquipment.AbilityContextClient — INHERITS → visual_script_client.contexts.vehicle_context.VehicleContextClient (Runtime class __bases__)
- VisualScriptEquipment.DynamicScriptComponent — DECLARES_METHOD → VisualScriptEquipment.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VisualScriptEquipment.DynamicScriptComponent — DECLARES_METHOD → VisualScriptEquipment.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VisualScriptEquipment.DynamicScriptComponent — DECLARES_METHOD → VisualScriptEquipment.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VisualScriptEquipment.DynamicScriptComponent — DECLARES_METHOD → VisualScriptEquipment.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VisualScriptEquipment.DynamicScriptComponent — DECLARES_PROPERTY → VisualScriptEquipment.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VisualScriptEquipment.DynamicScriptComponent — DECLARES_PROPERTY → VisualScriptEquipment.DynamicScriptComponent._isValid (Runtime property descriptor)
- VisualScriptEquipment.DynamicScriptComponent — DECLARES_PROPERTY → VisualScriptEquipment.DynamicScriptComponent.keyName (Runtime property descriptor)
- VisualScriptEquipment.DynamicScriptComponent — DECLARES_PROPERTY → VisualScriptEquipment.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VisualScriptEquipment.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.exit (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.getCtx (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.start (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.stop (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_METHOD → VisualScriptEquipment.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_PROPERTY → VisualScriptEquipment.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_PROPERTY → VisualScriptEquipment.IBattleSessionProvider.battleCache (Runtime property descriptor)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_PROPERTY → VisualScriptEquipment.IBattleSessionProvider.dynamic (Runtime property descriptor)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_PROPERTY → VisualScriptEquipment.IBattleSessionProvider.invitations (Runtime property descriptor)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_PROPERTY → VisualScriptEquipment.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- VisualScriptEquipment.IBattleSessionProvider — DECLARES_PROPERTY → VisualScriptEquipment.IBattleSessionProvider.shared (Runtime property descriptor)
- VisualScriptEquipment.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- VisualScriptEquipment.STAGES — DECLARES_METHOD → VisualScriptEquipment.STAGES.toString (Runtime class dictionary)
- VisualScriptEquipment.VisualScriptEquipment — DECLARES_METHOD → VisualScriptEquipment.VisualScriptEquipment._VisualScriptEquipment__update (Runtime class dictionary)
- VisualScriptEquipment.VisualScriptEquipment — DECLARES_METHOD → VisualScriptEquipment.VisualScriptEquipment._onAvatarReady (Runtime class dictionary)
- VisualScriptEquipment.VisualScriptEquipment — DECLARES_METHOD → VisualScriptEquipment.VisualScriptEquipment.canActivate (Runtime class dictionary)
- VisualScriptEquipment.VisualScriptEquipment — DECLARES_METHOD → VisualScriptEquipment.VisualScriptEquipment.onDestroy (Runtime class dictionary)
- VisualScriptEquipment.VisualScriptEquipment — DECLARES_METHOD → VisualScriptEquipment.VisualScriptEquipment.set_equipmentState (Runtime class dictionary)
- VisualScriptEquipment.VisualScriptEquipment — DECLARES_METHOD → VisualScriptEquipment.VisualScriptEquipment.set_errorState (Runtime class dictionary)
- VisualScriptEquipment.VisualScriptEquipment — DECLARES_METHOD → VisualScriptEquipment.VisualScriptEquipment.update (Runtime class dictionary)
- VisualScriptEquipment.VisualScriptEquipment — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VisualScriptEquipment — IMPORTS → BigWorld (Runtime module namespace reference)
- VisualScriptEquipment — IMPORTS → helpers.dependency (Runtime module namespace reference)
- VisualScriptEquipment — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:17Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 75 relationships.
