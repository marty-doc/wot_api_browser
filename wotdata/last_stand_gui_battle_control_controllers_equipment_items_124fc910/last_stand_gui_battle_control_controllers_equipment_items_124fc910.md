# last_stand.gui.battle_control.controllers.equipment_items runtime API

- Module: last_stand.gui.battle_control.controllers.equipment_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:13Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_control.controllers.equipment_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BOOSTER_FACTOR_NAMES", 
    "BigWorld", 
    "DEVICE_STATE_DESTROYED", 
    "DynComponentsGroup", 
    "DynComponentsGroupItem", 
    "DynComponentsGroupReplayItem", 
    "EQUIPMENT_STAGES", 
    "IBattleSessionProvider", 
    "LSDamageShield", 
    "LSEquipmentItem", 
    "LSEquipmentItemBase", 
    "LSEquipmentReplayItem", 
    "LSSituationalEquipmentItem", 
    "SERVER_TICK_LENGTH", 
    "VehicleMechanicKeys", 
    "_AbilityWithDuration", 
    "_ActivationError", 
    "_FastReload", 
    "_HpRepairAndCrewHeal", 
    "_LSInstantShot", 
    "_NitroEquipmentItem", 
    "_NitroEquipmentItemBase", 
    "_NitroEquipmentReplayItem", 
    "absolute_import", 
    "avatar_getter", 
    "ceil", 
    "decimal_round", 
    "dependency", 
    "division", 
    "getVehicleBoosterFactorsComponent", 
    "time", 
    "vehicle_getter", 
    "viewitems"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items.BOOSTER_FACTOR_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ABILITY_COST", 
    "ABILITY_DURATION", 
    "ABILITY_RADIUS", 
    "ALL", 
    "HEAL", 
    "OBELISK_TRANSLATED_DAMAGE", 
    "PICK_UP_RADIUS", 
    "PICK_UP_SOULS", 
    "RECEIVE_SOULS_AFTER_WAVE", 
    "RESTORE_SOULS_ON_RESPAWN", 
    "RETENTION_FACTORS", 
    "SOULS_CAPACITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items.DEVICE_STATE_DESTROYED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.battle_control.controllers.equipment_items.DynComponentsGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items.DynComponentsGroupItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items.DynComponentsGroupReplayItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES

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

### last_stand.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider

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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.equipment_items.LSDamageShield

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BLOCKED_COMPONENT", 
    "canActivate"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items.LSDamageShield.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSDamageShield", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDurationSeconds", 
    "_getUsageCost", 
    "canActivate"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem._getDurationSeconds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem._getUsageCost

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "inCriticalCondition"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupItem"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase.inCriticalCondition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDurationSeconds", 
    "_getUsageCost", 
    "canActivate", 
    "getCooldownPercents", 
    "update"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase", 
    "gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupReplayItem"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem._getDurationSeconds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem._getUsageCost

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem.getCooldownPercents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items.LSSituationalEquipmentItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupItem"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items.LSSituationalEquipmentItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items.LSSituationalEquipmentItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### last_stand.gui.battle_control.controllers.equipment_items.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items._ActivationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ActivationError(key, ctx)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "key"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items._ActivationError._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._ActivationError", 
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

### last_stand.gui.battle_control.controllers.equipment_items._ActivationError._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ActivationError object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._ActivationError", 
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

### last_stand.gui.battle_control.controllers.equipment_items._ActivationError._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ActivationError object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._ActivationError", 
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

### last_stand.gui.battle_control.controllers.equipment_items._ActivationError.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._ActivationError"
}

### last_stand.gui.battle_control.controllers.equipment_items._ActivationError.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._ActivationError"
}

### last_stand.gui.battle_control.controllers.equipment_items._FastReload

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEVICES", 
    "ERROR_NAME", 
    "INSTANT_RELOAD", 
    "_canActivateFast", 
    "_canActivateInstant", 
    "canActivate", 
    "getEntitiesIterator", 
    "guiSessionProvider"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items._FastReload._canActivateFast

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._FastReload", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items._FastReload._canActivateInstant

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._FastReload", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items._FastReload.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._FastReload", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items._FastReload.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._FastReload", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items._HpRepairAndCrewHeal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items._HpRepairAndCrewHeal.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._HpRepairAndCrewHeal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_COOLDOWN", 
    "activate", 
    "isInCooldown"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot.activate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot.isInCooldown

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase", 
    "last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "inCriticalCondition"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase", 
    "gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupItem"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase.inCriticalCondition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentReplayItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase", 
    "last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem"
  ]
}

### last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentReplayItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentReplayItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/equipment_items.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items.ceil

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ceil(x)\n\nReturn the ceiling of x as a float.\nThis is the smallest integral value >= x.", 
    "kind": "native_callable"
  }
}

### last_stand.gui.battle_control.controllers.equipment_items.decimal_round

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

### last_stand.gui.battle_control.controllers.equipment_items.getVehicleBoosterFactorsComponent

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/common/last_stand_common/ls_utils/boosters.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.equipment_items.viewitems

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

- last_stand.gui.battle_control.controllers.equipment_items.BOOSTER_FACTOR_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.DynComponentsGroupItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.DynComponentsGroupReplayItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.DynComponentsGroup — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.LSDamageShield — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.LSDamageShield.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSDamageShield — INHERITS → last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase.inCriticalCondition (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem._getDurationSeconds (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem._getUsageCost (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem — INHERITS → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem._getDurationSeconds (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem._getUsageCost (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem.getCooldownPercents (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem.update (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupReplayItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem — INHERITS → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.LSSituationalEquipmentItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items.LSSituationalEquipmentItem.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items.LSSituationalEquipmentItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration — INHERITS → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._ActivationError — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items._ActivationError._asdict (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._ActivationError — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items._ActivationError._make (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._ActivationError — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items._ActivationError._replace (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._ActivationError — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.equipment_items._ActivationError.ctx (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items._ActivationError — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.equipment_items._ActivationError.key (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.equipment_items._ActivationError — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._FastReload — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items._FastReload._canActivateFast (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._FastReload — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items._FastReload._canActivateInstant (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._FastReload — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items._FastReload.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._FastReload — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items._FastReload.getEntitiesIterator (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._FastReload — INHERITS → last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._HpRepairAndCrewHeal — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items._HpRepairAndCrewHeal.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._HpRepairAndCrewHeal — INHERITS → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot.activate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot.isInCooldown (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._LSInstantShot — INHERITS → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase.inCriticalCondition (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase — INHERITS → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentItemBase (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItem.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItem — INHERITS → last_stand.gui.battle_control.controllers.equipment_items._AbilityWithDuration (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItem — INHERITS → last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentReplayItem — DECLARES_METHOD → last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentReplayItem.canActivate (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentReplayItem — INHERITS → last_stand.gui.battle_control.controllers.equipment_items.LSEquipmentReplayItem (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentReplayItem — INHERITS → last_stand.gui.battle_control.controllers.equipment_items._NitroEquipmentItemBase (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.equipment_items — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.equipment_items — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.equipment_items — IMPORTS → gui.battle_control.vehicle_getter (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.equipment_items — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.equipment_items — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:13Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 91 relationships.
