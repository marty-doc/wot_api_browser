# story_mode.gui.battle_control.controllers.messages_controller runtime API

- Module: story_mode.gui.battle_control.controllers.messages_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:59Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### story_mode.gui.battle_control.controllers.messages_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BattleMessagesController", 
    "BattleMessagesPlayer", 
    "BattleReplay", 
    "StoryModeBattleMessagesController", 
    "StoryModeBattleMessagesPlayer", 
    "absolute_import"
  ]
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_BattleMessagesController__getDamageInfo", 
    "_BattleMessagesController__getEntityString", 
    "_BattleMessagesController__getEntityStringDeathZone", 
    "_BattleMessagesController__getKillInfo", 
    "_BattleMessagesController__initSpecEntityStringFuncsByCode", 
    "_BattleMessagesController__specEntityStringByCode", 
    "_arenaDP", 
    "_arenaVisitor", 
    "_attackReasonCodes", 
    "_battleCtx", 
    "_buffer", 
    "_eManager", 
    "_getAttackReasonCodes", 
    "_getEntityType", 
    "_isUIPopulated", 
    "getControllerID", 
    "onShowDestructibleEntityMessageByCode", 
    "onShowPlayerMessageByCode", 
    "onShowPlayerMessageByKey", 
    "onShowVehicleErrorByKey", 
    "onShowVehicleMessageByCode", 
    "onShowVehicleMessageByKey", 
    "onUIPopulated", 
    "showAllyHitMessage", 
    "showDestructibleEntityDestroyedMessage", 
    "showVehicleDamageInfo", 
    "showVehicleError", 
    "showVehicleKilledMessage", 
    "showVehicleMessage", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getDamageInfo

- Kind: method
- Signature: (self, avatar, code, entityID, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "avatar", 
      "code", 
      "entityID", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getEntityString

- Kind: method
- Signature: (self, avatar, entityID, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "avatar", 
      "entityID", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getEntityStringDeathZone

- Kind: method
- Signature: (self, avatar, entityID, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "avatar", 
      "entityID", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getKillInfo

- Kind: method
- Signature: (self, avatar, targetID, attackerID, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "avatar", 
      "targetID", 
      "attackerID", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__initSpecEntityStringFuncsByCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._getAttackReasonCodes

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._getEntityType

- Kind: method
- Signature: (self, avatar, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "avatar", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.onUIPopulated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showAllyHitMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showDestructibleEntityDestroyedMessage

- Kind: method
- Signature: (self, avatar, destructibleID, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "avatar", 
      "destructibleID", 
      "attackerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleDamageInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "avatar", 
      "code", 
      "targetID", 
      "entityID", 
      "extra", 
      "equipmentID", 
      "ignoreMessages"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleKilledMessage

- Kind: method
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "avatar", 
      "targetID", 
      "attackerID", 
      "equipmentID", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleMessagesPlayer__onWatcherNotify", 
    "showAllyHitMessage", 
    "showDestructibleEntityDestroyedMessage", 
    "showInfoMessage", 
    "showVehicleDamageInfo", 
    "showVehicleError", 
    "showVehicleKilledMessage", 
    "showVehicleMessage", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
  ]
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer._BattleMessagesPlayer__onWatcherNotify

- Kind: method
- Signature: (self, message, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showAllyHitMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showDestructibleEntityDestroyedMessage

- Kind: method
- Signature: (self, avatar, destructibleID, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "avatar", 
      "destructibleID", 
      "attackerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showInfoMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "withBuffer", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleDamageInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "avatar", 
      "code", 
      "targetID", 
      "entityID", 
      "extra", 
      "equipmentID", 
      "ignoreMessages"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleKilledMessage

- Kind: method
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "avatar", 
      "targetID", 
      "attackerID", 
      "equipmentID", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/msgs_ctrl.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "showDestructibleEntityDestroyedMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
  ]
}

### story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesController.showDestructibleEntityDestroyedMessage

- Kind: method
- Signature: (self, avatar, destructibleID, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "avatar", 
      "destructibleID", 
      "attackerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/messages_controller.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "showDestructibleEntityDestroyedMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
  ]
}

### story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesPlayer.showDestructibleEntityDestroyedMessage

- Kind: method
- Signature: (self, avatar, destructibleID, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "avatar", 
      "destructibleID", 
      "attackerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/messages_controller.py", 
    "first_line": 13, 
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

- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getDamageInfo (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getEntityString (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getEntityStringDeathZone (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getKillInfo (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__initSpecEntityStringFuncsByCode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._getAttackReasonCodes (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._getEntityType (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.getControllerID (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.onUIPopulated (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showAllyHitMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleDamageInfo (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleError (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleKilledMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.startControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.stopControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer._BattleMessagesPlayer__onWatcherNotify (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showAllyHitMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showInfoMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleDamageInfo (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleError (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleKilledMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.startControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.stopControl (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer — INHERITS → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesController.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesController — INHERITS → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesPlayer.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesPlayer — INHERITS → gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.messages_controller — IMPORTS → BattleReplay (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:59Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 34 relationships.
