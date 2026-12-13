# gui.Scaleform.daapi.view.common.battle_royale.br_helpers runtime API

- Module: gui.Scaleform.daapi.view.common.battle_royale.br_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:31Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "BATTLE_ROYALE_SCENE", 
    "BR_PROGRESSION_TOKEN", 
    "BigWorld", 
    "CommandMapping", 
    "IHangarSpaceSwitchController", 
    "ILobbyContext", 
    "ITEM_TYPES", 
    "_getProgressionPointBonus", 
    "_logger", 
    "absolute_import", 
    "canVehicleSpawnBot", 
    "currentHangarIsBattleRoyale", 
    "dependency", 
    "getAvailableNationsNames", 
    "getAvailableVehicleTypes", 
    "getCircularVisionAngle", 
    "getEquipmentById", 
    "getHotKeyInfoListByIndex", 
    "getHotKeyList", 
    "getHotKeyString", 
    "getHotKeysInfo", 
    "getSmokeDataByPredicate", 
    "isAdditionalModule", 
    "isIncorrectVehicle", 
    "logging", 
    "math", 
    "parseIntCompactDescr", 
    "parseSmokeData", 
    "sortQuestsByProgressionPointBonus", 
    "vehicles"
  ]
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.BATTLE_ROYALE_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.BR_PROGRESSION_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController.hangarSpaceUpdate

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers._getProgressionPointBonus

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.canVehicleSpawnBot

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.currentHangarIsBattleRoyale

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getAvailableNationsNames

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getAvailableVehicleTypes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getCircularVisionAngle

- Kind: function
- Signature: (vehicle=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getEquipmentById

- Kind: function
- Signature: (equipmentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getHotKeyInfoListByIndex

- Kind: function
- Signature: (index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getHotKeyList

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getHotKeyString

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getHotKeysInfo

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.getSmokeDataByPredicate

- Kind: function
- Signature: (smokeInfo, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.isAdditionalModule

- Kind: function
- Signature: (level, unlocks, moduleGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.isIncorrectVehicle

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.parseSmokeData

- Kind: function
- Signature: (smokesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.common.battle_royale.br_helpers.sortQuestsByProgressionPointBonus

- Kind: function
- Signature: (quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.IHangarSpaceSwitchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.battle_royale.br_helpers — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:31Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 45 relationships.
