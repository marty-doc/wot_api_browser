# cgf_components.rtpc_component_manager runtime API

- Module: cgf_components.rtpc_component_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:47Z
- Symbols: 196
- Resources: 0

## Runtime symbols

### cgf_components.rtpc_component_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CGF", 
    "IBattleSessionProvider", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "RTPCComponent", 
    "RTPCComponentSystem", 
    "RTPCSourceType", 
    "RemainingAmmoClipPercentGetter", 
    "Vehicle", 
    "absolute_import", 
    "dependency", 
    "getVehicleEntityByVehicleGameObject", 
    "typing"
  ]
}

### cgf_components.rtpc_component_manager.IBattleSessionProvider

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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

### cgf_components.rtpc_component_manager.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

### cgf_components.rtpc_component_manager.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

### cgf_components.rtpc_component_manager.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

### cgf_components.rtpc_component_manager.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

### cgf_components.rtpc_component_manager.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider"
}

### cgf_components.rtpc_component_manager.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.IBattleSessionProvider", 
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

### cgf_components.rtpc_component_manager.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.rtpc_component_manager.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.rtpc_component_manager.RTPCComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRTPCs", 
    "setRTPC", 
    "setRTPCsBySourceType", 
    "trySetRTPC"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.rtpc_component_manager.RTPCComponent.getRTPCs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getRTPCs(self: Sound.RTPCComponent) -> Dict[unicode, BW::RTPCComponent::RTPC]


Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.RTPCComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getRTPCs(self: Sound.RTPCComponent) -> Dict[unicode, BW::RTPCComponent::RTPC]\n", 
    "kind": "native_callable"
  }
}

### cgf_components.rtpc_component_manager.RTPCComponent.setRTPC

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRTPC(self: Sound.RTPCComponent, arg0: unicode, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.RTPCComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRTPC(self: Sound.RTPCComponent, arg0: unicode, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.rtpc_component_manager.RTPCComponent.setRTPCsBySourceType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRTPCsBySourceType(self: Sound.RTPCComponent, arg0: BW::RTPCComponent::RTPCSourceType, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.RTPCComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRTPCsBySourceType(self: Sound.RTPCComponent, arg0: BW::RTPCComponent::RTPCSourceType, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.rtpc_component_manager.RTPCComponent.trySetRTPC

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

trySetRTPC(self: Sound.RTPCComponent, arg0: unicode, arg1: float) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.RTPCComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "trySetRTPC(self: Sound.RTPCComponent, arg0: unicode, arg1: float) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_components.rtpc_component_manager.RTPCComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "RTCPActivated", 
    "RTCPDeactivated", 
    "RTCPIterate", 
    "Reactions", 
    "VehicleAccess", 
    "_RTPCComponentSystem__sessionProvider", 
    "getVehicleComponentForRTPC", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.rtpc_component_manager.RTPCComponentSystem.getVehicleComponentForRTPC

- Kind: method
- Signature: (self, rtpcGameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.RTPCComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rtpcGameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rtpc_component_manager.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.RTPCComponentSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.RTPCComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rtpc_component_manager.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.RTPCComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.RTPCComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/rtpc_component_manager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.RTPCSourceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  DISTANCE_TO_CANNON

  VALUE

  REMAINING_AMMO_CLIP_PERCENT

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DISTANCE_TO_CANNON", 
    "REMAINING_AMMO_CLIP_PERCENT", 
    "VALUE", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### cgf_components.rtpc_component_manager.RTPCSourceType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.RTPCSourceType"
}

### cgf_components.rtpc_component_manager.RemainingAmmoClipPercentGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.rtpc_component_manager.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 148, 
  "attribute_names": [
    "_Vehicle__appearanceCache", 
    "_Vehicle__checkDelayedRespawn", 
    "_Vehicle__getCollisionComponent", 
    "_Vehicle__getDynamicImpulse", 
    "_Vehicle__getImpulse", 
    "_Vehicle__initAdditionalFilters", 
    "_Vehicle__logVehicle", 
    "_Vehicle__onActivateAppearance", 
    "_Vehicle__onAppearanceReady", 
    "_Vehicle__onCreateAppearanceComponents", 
    "_Vehicle__onVehicleDeath", 
    "_Vehicle__onVehicleInfoAdded", 
    "_Vehicle__resetAppearance", 
    "_Vehicle__setDamageStickers", 
    "_Vehicle__settingsCore", 
    "_Vehicle__showDynamicCollisionEffect", 
    "_Vehicle__showStaticCollisionEffect", 
    "_Vehicle__specialSounds", 
    "_Vehicle__startWGPhysics", 
    "_Vehicle__stopExtras", 
    "_Vehicle__stopWGPhysics", 
    "_Vehicle__updateCachedStunInfo", 
    "_Vehicle__updateModifiers", 
    "_isDestructibleMayBeBroken", 
    "activeGunIndexes", 
    "addCameraCollider", 
    "addModel", 
    "battleModifiers", 
    "calcMaxComponentIdx", 
    "cameraTargetMatrix", 
    "changeVehicleExtrasSetting", 
    "collideSegmentExt", 
    "confirmTurretDetachment", 
    "deferredRespawnVehicle", 
    "delModel", 
    "drawEdge", 
    "dualGunIndex", 
    "events", 
    "getAimParams", 
    "getBounds", 
    "getDescr", 
    "getExtraHitPoint", 
    "getGunBurstParams", 
    "getMasterVehID", 
    "getMatinfo", 
    "getOptionalDevices", 
    "getServerGunAngles", 
    "getSiegeSwitchTimeLeft", 
    "getSpeed", 
    "getStunInfo", 
    "getVehicleMechanicComponent", 
    "getVseContextInstance", 
    "guiSessionProvider", 
    "hasMovingFlags", 
    "hasSpeedometer", 
    "isAlive", 
    "isEnteringWorld", 
    "isMainMultiGun", 
    "isOnFire", 
    "isPitchHullAimingAvailable", 
    "isPlayerTeam", 
    "isPostmortemViewPointDefined", 
    "isScout", 
    "isTrackWithinTrack", 
    "isTurretDetached", 
    "isTurretDetachmentConfirmationNeeded", 
    "isTurretMarkedForDetachment", 
    "isWheeledTech", 
    "label", 
    "lobbyContext", 
    "maxHealth", 
    "notifyInputKeysDown", 
    "onActiveDualGunChanged", 
    "onArenaDestroyed", 
    "onDebuffEffectApplied", 
    "onDestroy", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onExtraHitted", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "onPushed", 
    "onSiegeStateUpdated", 
    "onStaticCollision", 
    "onVehiclePickup", 
    "quickShellChangerIsActive", 
    "refreshNationalVoice", 
    "reload", 
    "removeCameraCollider", 
    "removeEdge", 
    "resetProperties", 
    "respawnVehicle", 
    "set_burnoutLevel", 
    "set_crewCompactDescrs", 
    "set_customRoleSlotTypeId", 
    "set_damageStickers", 
    "set_disabledSwitches", 
    "set_dotEffect", 
    "set_engineMode", 
    "set_enhancements", 
    "set_gunAnglesPacked", 
    "set_health", 
    "set_isBlockingCapture", 
    "set_isCrewActive", 
    "set_isHidden", 
    "set_isSpeedCapturing", 
    "set_isStrafing", 
    "set_onRespawnReloadTimeFactor", 
    "set_perks", 
    "set_perksRibbonNotify", 
    "set_postmortemViewPointName", 
    "set_publicInfo", 
    "set_publicStateModifiers", 
    "set_quickShellChangerFactor", 
    "set_remoteCamera", 
    "set_setups", 
    "set_setupsIndexes", 
    "set_siegeState", 
    "set_steeringAngles", 
    "set_stunInfo", 
    "set_vehPostProgression", 
    "set_wheelsScroll", 
    "set_wheelsState", 
    "show", 
    "showAmmoBayEffect", 
    "showCollisionEffect", 
    "showDamageFromExplosion", 
    "showDamageFromShot", 
    "showRammingEffect", 
    "showShooting", 
    "showSplashHitEffect", 
    "showVehicleCollisionEffect", 
    "speedInfo", 
    "startGUIVisual", 
    "startVisual", 
    "stopGUIVisual", 
    "stopVisual", 
    "turnoffThrottle", 
    "twinGunIndexes", 
    "typeCompDescr", 
    "updateLaserSight", 
    "updateStunInfo", 
    "updateTimeBetweenShots", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
    "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
  ]
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "speed", 
      "maxHealth"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "logger", 
      "msg"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1752, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appearance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDeadStarted"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "energy", 
      "destrMaxHealth", 
      "hitPoint", 
      "surfNormal"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "energy", 
      "effectIdx", 
      "hitPoint", 
      "normal", 
      "isTrackCollision", 
      "damageFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "endTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "addedExtras", 
      "removedExtras"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "chunkID", 
      "itemIndex", 
      "matKind", 
      "itemFilename", 
      "itemScale", 
      "vehSpeed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extraName", 
      "newValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startPoint", 
      "endPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleObj"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceSimpleEdge"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnCompactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "partIndex", 
      "matKind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanicKey"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contextName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "movementDir", 
      "rotationDir", 
      "handbrakeFired"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dualGunIndex", 
      "switchTimes"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "applied"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extraIndex", 
      "hitPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "newHealth", 
      "oldHealth", 
      "attackerID", 
      "attackReasonID", 
      "attackReasonExtID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "z"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newState", 
      "timeToNextMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "energy", 
      "point", 
      "normal", 
      "miscFlags", 
      "damage", 
      "destrEffectIdx", 
      "destrMaxHealth"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceSimpleEdge"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vID", 
      "compactDescr", 
      "outfitCompactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1052, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_None"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "mode", 
      "fireballVolume", 
      "projectedTurretSpeed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "hitPos", 
      "collisionEffectName", 
      "collisionNormal", 
      "isTracks", 
      "damageFactor", 
      "impulse", 
      "pcEnergy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "collisionVehicle", 
      "", 
      "False", 
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "attackerID", 
      "center", 
      "effectsIndex", 
      "damage", 
      "damageFactor", 
      "gunInstallationIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "attackerID", 
      "hitPoints", 
      "effectsIndex", 
      "prefabEffIndex", 
      "damage", 
      "damageFactor", 
      "lastMaterialIsShield", 
      "shellVelocity", 
      "gunInstallationIndex"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "energy", 
      "speedDiff", 
      "point"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "burstCount", 
      "currentGuns", 
      "shellType", 
      "isPredictedShot"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectsIndex", 
      "damageFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pos", 
      "delta_spd", 
      "energy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isTakesAim", 
      "beamMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.rtpc_component_manager.Vehicle.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.Vehicle.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.rtpc_component_manager.Vehicle"
}

### cgf_components.rtpc_component_manager.getVehicleEntityByVehicleGameObject

- Kind: function
- Signature: (vehicleGameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleGameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_common/cgf_helpers.py", 
    "first_line": 16, 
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

- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.exit (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.getCtx (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.start (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.stop (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.rtpc_component_manager.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.IBattleSessionProvider.battleCache (Runtime property descriptor)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.IBattleSessionProvider.dynamic (Runtime property descriptor)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.IBattleSessionProvider.invitations (Runtime property descriptor)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.IBattleSessionProvider.shared (Runtime property descriptor)
- cgf_components.rtpc_component_manager.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.rtpc_component_manager.RTPCComponentSystem — DECLARES_METHOD → cgf_components.rtpc_component_manager.RTPCComponentSystem.getVehicleComponentForRTPC (Runtime class dictionary)
- cgf_components.rtpc_component_manager.RTPCComponentSystem — DECLARES_METHOD → cgf_components.rtpc_component_manager.RTPCComponentSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.rtpc_component_manager.RTPCComponentSystem — DECLARES_METHOD → cgf_components.rtpc_component_manager.RTPCComponentSystem.update (Runtime class dictionary)
- cgf_components.rtpc_component_manager.RTPCComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.rtpc_component_manager.RTPCComponent — DECLARES_METHOD → cgf_components.rtpc_component_manager.RTPCComponent.getRTPCs (Runtime class dictionary)
- cgf_components.rtpc_component_manager.RTPCComponent — DECLARES_METHOD → cgf_components.rtpc_component_manager.RTPCComponent.setRTPC (Runtime class dictionary)
- cgf_components.rtpc_component_manager.RTPCComponent — DECLARES_METHOD → cgf_components.rtpc_component_manager.RTPCComponent.setRTPCsBySourceType (Runtime class dictionary)
- cgf_components.rtpc_component_manager.RTPCComponent — DECLARES_METHOD → cgf_components.rtpc_component_manager.RTPCComponent.trySetRTPC (Runtime class dictionary)
- cgf_components.rtpc_component_manager.RTPCComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.rtpc_component_manager.RTPCSourceType — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.RTPCSourceType.name (Runtime property descriptor)
- cgf_components.rtpc_component_manager.RTPCSourceType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- cgf_components.rtpc_component_manager.RemainingAmmoClipPercentGetter — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.addCameraCollider (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.addModel (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.collideSegmentExt (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.delModel (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.drawEdge (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.getAimParams (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.getBounds (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.getDescr (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.getExtraHitPoint (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.getGunBurstParams (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.getMasterVehID (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.getMatinfo (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.getOptionalDevices (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.getServerGunAngles (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.getSpeed (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.getStunInfo (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.getVseContextInstance (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.isAlive (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.isOnFire (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.onArenaDestroyed (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.onDestroy (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.onExtraHitted (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.onHealthChanged (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.onPushed (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.onStaticCollision (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.onVehiclePickup (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.refreshNationalVoice (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.reload (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.removeCameraCollider (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.removeEdge (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.resetProperties (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.respawnVehicle (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_burnoutLevel (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_damageStickers (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_disabledSwitches (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_dotEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_engineMode (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_enhancements (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_health (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_isCrewActive (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_isHidden (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_isStrafing (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_perks (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_publicInfo (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_remoteCamera (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_setups (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_setupsIndexes (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_siegeState (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_steeringAngles (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_stunInfo (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_vehPostProgression (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_wheelsScroll (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.set_wheelsState (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.show (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.showCollisionEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.showDamageFromShot (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.showRammingEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.showShooting (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.showSplashHitEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.startGUIVisual (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.startVisual (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.stopGUIVisual (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.stopVisual (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.turnoffThrottle (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.updateLaserSight (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.updateStunInfo (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_METHOD → cgf_components.rtpc_component_manager.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.activeGunIndexes (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.battleModifiers (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.dualGunIndex (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.events (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.hasMovingFlags (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.hasSpeedometer (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.isEnteringWorld (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.isMainMultiGun (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.isPlayerTeam (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.isScout (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.isTurretDetached (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.isWheeledTech (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.label (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.maxHealth (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.speedInfo (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.twinGunIndexes (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.typeCompDescr (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — DECLARES_PROPERTY → cgf_components.rtpc_component_manager.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- cgf_components.rtpc_component_manager.Vehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- cgf_components.rtpc_component_manager.Vehicle — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- cgf_components.rtpc_component_manager.Vehicle — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- cgf_components.rtpc_component_manager — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.rtpc_component_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- cgf_components.rtpc_component_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:47Z | runtime_introspection | Read-only REPL inventory: 196 symbols and 197 relationships.
