# story_mode.gui.battle_control.controllers.messages_controller runtime API

- Module: story_mode.gui.battle_control.controllers.messages_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:27Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### story_mode.gui.battle_control.controllers.messages_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 36, 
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
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getEntityString

- Kind: method
- Signature: (self, avatar, entityID, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getEntityStringDeathZone

- Kind: method
- Signature: (self, avatar, entityID, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__getKillInfo

- Kind: method
- Signature: (self, avatar, targetID, attackerID, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._BattleMessagesController__initSpecEntityStringFuncsByCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._getAttackReasonCodes

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController._getEntityType

- Kind: method
- Signature: (self, avatar, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.onUIPopulated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showAllyHitMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showDestructibleEntityDestroyedMessage

- Kind: method
- Signature: (self, avatar, destructibleID, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleDamageInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleKilledMessage

- Kind: method
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.showVehicleMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showAllyHitMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showDestructibleEntityDestroyedMessage

- Kind: method
- Signature: (self, avatar, destructibleID, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showInfoMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleDamageInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleKilledMessage

- Kind: method
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.showVehicleMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

### story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.BattleMessagesPlayer"
}

### story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesController"
}

### story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "story_mode.gui.battle_control.controllers.messages_controller.StoryModeBattleMessagesPlayer"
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

- 2026-12-13T12:36:27Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 34 relationships.
