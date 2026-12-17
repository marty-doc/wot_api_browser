# frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl runtime API

- Module: frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:03Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "EpicEquipmentsController", 
    "EpicReplayEquipmentController", 
    "FLBattleReservesModifier", 
    "IBattleSessionProvider", 
    "MethodsRules", 
    "STAGES", 
    "absolute_import", 
    "dependency", 
    "equipment_ctrl", 
    "viewitems", 
    "viewvalues"
  ]
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "cancel", 
    "resetEquipment", 
    "sessionProvider", 
    "setEquipment", 
    "setServerPrevStage"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.resetEquipment

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.setEquipment

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.setServerPrevStage

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_EpicReplayEquipmentController__callbackID", 
    "_EpicReplayEquipmentController__callbackTimeID", 
    "_EpicReplayEquipmentController__percentGetters", 
    "_EpicReplayEquipmentController__percents", 
    "_EpicReplayEquipmentController__resetTimers", 
    "_EpicReplayEquipmentController__tick", 
    "_EpicReplayEquipmentController__tickInSeconds", 
    "_EpicReplayEquipmentController__timeGetters", 
    "_EpicReplayEquipmentController__timeLoop", 
    "_EpicReplayEquipmentController__timeLoopInSeconds", 
    "_EpicReplayEquipmentController__times", 
    "canActivate", 
    "changeSetting", 
    "changeSettingByTag", 
    "clear", 
    "createItem", 
    "getActivationCode", 
    "getEquipmentByKey", 
    "getEquipmentKey", 
    "resetEquipment", 
    "setEquipment"
  ], 
  "bases": [
    "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController"
  ]
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__resetTimers

- Kind: method
- Signature: (self, intCD, stage, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "stage", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__tickInSeconds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__timeLoop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__timeLoopInSeconds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.changeSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "avatar", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.changeSettingByTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tag", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.createItem

- Kind: method
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "descriptor", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getActivationCode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getEquipmentByKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getEquipmentKey

- Kind: method
- Signature: (self, intCD, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/battle_control/controllers/consumables/epic_equipment_ctrl.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.resetEquipment

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.setEquipment

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.FLBattleReservesModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FAST", 
    "RANDOM", 
    "STANDARD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider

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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider"
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.delay

- Kind: method
- Signature: (self, delayerName, notification, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delayerName", 
      "notification"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.isDelayerProcessed

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.isSkipable

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.processDelayer

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.skip

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.skipListenerNotification

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.STAGES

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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.STAGES", 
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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.viewitems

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

### frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.viewvalues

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
    "first_line": 296, 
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

- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.cancel (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.resetEquipment (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.setEquipment (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController.setServerPrevStage (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__resetTimers (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__tick (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__tickInSeconds (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__timeLoop (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController._EpicReplayEquipmentController__timeLoopInSeconds (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.canActivate (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.changeSetting (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.changeSettingByTag (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.clear (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.createItem (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getActivationCode (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getEquipmentByKey (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.getEquipmentKey (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.resetEquipment (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController.setEquipment (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicReplayEquipmentController — INHERITS → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.EpicEquipmentsController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.FLBattleReservesModifier — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.clear (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.delay (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.isSkipable (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.processDelayer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.skip (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules.skipListenerNotification (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.MethodsRules — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.STAGES — DECLARES_METHOD → frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl.STAGES.toString (Runtime class dictionary)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl — IMPORTS → gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.consumables.epic_equipment_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:03Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 70 relationships.
