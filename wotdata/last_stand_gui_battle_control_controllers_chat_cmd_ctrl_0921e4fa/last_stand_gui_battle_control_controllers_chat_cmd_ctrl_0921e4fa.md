# last_stand.gui.battle_control.controllers.chat_cmd_ctrl runtime API

- Module: last_stand.gui.battle_control.controllers.chat_cmd_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:57Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "ChatCommandsController", 
    "CommandMapping", 
    "ILSController", 
    "LSChatCommandsController", 
    "LS_BATTLE_CHAT_COMMANDS", 
    "absolute_import", 
    "dependency"
  ]
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_ChatCommandsController__ammo", 
    "_ChatCommandsController__arenaDP", 
    "_ChatCommandsController__feedback", 
    "_ChatCommandsController__getAimedAtVehicleOrObject", 
    "_ChatCommandsController__getReloadTime", 
    "_ChatCommandsController__isEnabled", 
    "_ChatCommandsController__isProhibitedToSendIfDeadOrObserver", 
    "_ChatCommandsController__isSPG", 
    "_ChatCommandsController__isSPGAndInStrategicOrArtyMode", 
    "_ChatCommandsController__isTargetCorrect", 
    "_ChatCommandsController__markersManager", 
    "_ChatCommandsController__onBattleCommunicationChanged", 
    "_ChatCommandsController__onMarkersManagerMarkersCreated", 
    "_ChatCommandsController__sendChatCommand", 
    "_aimOffset", 
    "_uiPlayerSatisfactionRatingLogger", 
    "battleCommunications", 
    "commendationsCtrl", 
    "getAimedAtTargetData", 
    "getControllerID", 
    "getReplyStateForTargetIDAndMarkerType", 
    "handleChatCommand", 
    "handleContexChatCommand", 
    "isTargetAllyCommittedToMe", 
    "proto", 
    "sendAdvancedPositionPing", 
    "sendAttentionToObjective", 
    "sendAttentionToPosition3D", 
    "sendCancelReplyChatCommand", 
    "sendClearChatCommandsFromTarget", 
    "sendCommand", 
    "sendCommandToBase", 
    "sendEpicGlobalCommand", 
    "sendReloadingCommand", 
    "sendReplyChatCommand", 
    "sendTargetedCommand", 
    "sessionProvider", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getAimedAtVehicleOrObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getReloadTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isProhibitedToSendIfDeadOrObserver

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPG

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPGAndInStrategicOrArtyMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isTargetCorrect

- Kind: method
- Signature: (self, player, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onBattleCommunicationChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onMarkersManagerMarkersCreated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__sendChatCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getAimedAtTargetData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getReplyStateForTargetIDAndMarkerType

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.isTargetAllyCommittedToMe

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAdvancedPositionPing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToObjective

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToPosition3D

- Kind: method
- Signature: (self, position, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCancelReplyChatCommand

- Kind: method
- Signature: (self, targetID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendClearChatCommandsFromTarget

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommand

- Kind: method
- Signature: (self, cmdName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommandToBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendEpicGlobalCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReloadingCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReplyChatCommand

- Kind: method
- Signature: (self, targetID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendTargetedCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LSChatCommandsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_lsCtrl", 
    "handleContexChatCommand"
  ], 
  "bases": [
    "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
  ]
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LSChatCommandsController.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LSChatCommandsController"
}

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LS_BATTLE_CHAT_COMMANDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LS_OBELISK", 
    "LS_OBELISK_HELP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getAimedAtVehicleOrObject (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getReloadTime (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isProhibitedToSendIfDeadOrObserver (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPG (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPGAndInStrategicOrArtyMode (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isTargetCorrect (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onBattleCommunicationChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onMarkersManagerMarkersCreated (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__sendChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getAimedAtTargetData (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getControllerID (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getReplyStateForTargetIDAndMarkerType (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.isTargetAllyCommittedToMe (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAdvancedPositionPing (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToObjective (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToPosition3D (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCancelReplyChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendClearChatCommandsFromTarget (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommandToBase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendEpicGlobalCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReloadingCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReplyChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendTargetedCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.startControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.stopControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LSChatCommandsController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LSChatCommandsController.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LSChatCommandsController — INHERITS → gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LS_BATTLE_CHAT_COMMANDS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → CommandMapping (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:57Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 57 relationships.
