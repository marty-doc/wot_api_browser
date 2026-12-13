# comp7.helpers.comp7_server_settings runtime API

- Module: comp7.helpers.comp7_server_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:17Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### comp7.helpers.comp7_server_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BattleReplay", 
    "Comp7Config", 
    "Comp7Division", 
    "Comp7RanksConfig", 
    "Comp7RewardsConfig", 
    "Comp7ServerSettings", 
    "Configs", 
    "Event", 
    "EventManager", 
    "ILobbyContext", 
    "_Comp7QualificationConfig", 
    "_logger", 
    "absolute_import", 
    "copy", 
    "dependency", 
    "logging", 
    "makeTupleByDict", 
    "settingsBlock", 
    "typing", 
    "viewitems"
  ]
}

### comp7.helpers.comp7_server_settings.Comp7Config

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_preprocessData", 
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings.SettingsBlock"
  ]
}

### comp7.helpers.comp7_server_settings.Comp7Config._preprocessData

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7Config"
}

### comp7.helpers.comp7_server_settings.Comp7Config.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7Config"
}

### comp7.helpers.comp7_server_settings.Comp7Division

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_Comp7Division__compare", 
    "activityPointsPerBattle", 
    "dvsnID", 
    "hasRankInactivity", 
    "index", 
    "range", 
    "rank", 
    "ratingPointsPenalty", 
    "seasonPoints", 
    "serialIdx", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.helpers.comp7_server_settings.Comp7Division._Comp7Division__compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7Division"
}

### comp7.helpers.comp7_server_settings.Comp7RanksConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7RanksConfig__dictDivisionsToComp7Divisions", 
    "_preprocessData", 
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings.SettingsBlock"
  ]
}

### comp7.helpers.comp7_server_settings.Comp7RanksConfig._Comp7RanksConfig__dictDivisionsToComp7Divisions

- Kind: method
- Signature: (cls, divisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7RanksConfig"
}

### comp7.helpers.comp7_server_settings.Comp7RanksConfig._preprocessData

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7RanksConfig"
}

### comp7.helpers.comp7_server_settings.Comp7RanksConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7RanksConfig"
}

### comp7.helpers.comp7_server_settings.Comp7RewardsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "defaults", 
    "getCosts"
  ], 
  "bases": [
    "helpers.server_settings.SettingsBlock"
  ]
}

### comp7.helpers.comp7_server_settings.Comp7RewardsConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7RewardsConfig"
}

### comp7.helpers.comp7_server_settings.Comp7RewardsConfig.getCosts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7RewardsConfig"
}

### comp7.helpers.comp7_server_settings.Comp7ServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_Comp7ServerSettings__lobbyContext", 
    "_Comp7ServerSettings__onServerSettingsChanged", 
    "_Comp7ServerSettings__setInitValues", 
    "_Comp7ServerSettings__update", 
    "_Comp7ServerSettings__updateComp7", 
    "_Comp7ServerSettings__updateComp7PrestigeRanks", 
    "_Comp7ServerSettings__updateComp7Rewards", 
    "comp7Config", 
    "comp7RanksConfig", 
    "comp7RewardsConfig", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

### comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__setInitValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

### comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__update

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

### comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__updateComp7

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

### comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__updateComp7PrestigeRanks

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

### comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__updateComp7Rewards

- Kind: method
- Signature: (self, targetSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

### comp7.helpers.comp7_server_settings.Comp7ServerSettings.comp7Config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

### comp7.helpers.comp7_server_settings.Comp7ServerSettings.comp7RanksConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

### comp7.helpers.comp7_server_settings.Comp7ServerSettings.comp7RewardsConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

### comp7.helpers.comp7_server_settings.Comp7ServerSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Comp7ServerSettings"
}

### comp7.helpers.comp7_server_settings.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "COMP7_CONFIG", 
    "COMP7_RANKS_CONFIG", 
    "COMP7_REWARDS_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.helpers.comp7_server_settings.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### comp7.helpers.comp7_server_settings.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.Event"
}

### comp7.helpers.comp7_server_settings.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.helpers.comp7_server_settings.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.EventManager"
}

### comp7.helpers.comp7_server_settings.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.helpers.comp7_server_settings.EventManager"
}

### comp7.helpers.comp7_server_settings.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.EventManager"
}

### comp7.helpers.comp7_server_settings.ILobbyContext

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

### comp7.helpers.comp7_server_settings.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings.ILobbyContext"
}

### comp7.helpers.comp7_server_settings._Comp7QualificationConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings.SettingsBlock"
  ]
}

### comp7.helpers.comp7_server_settings._Comp7QualificationConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.helpers.comp7_server_settings._Comp7QualificationConfig"
}

### comp7.helpers.comp7_server_settings._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7.helpers.comp7_server_settings.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.helpers.comp7_server_settings.settingsBlock

- Kind: function
- Signature: (className, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.helpers.comp7_server_settings.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- comp7.helpers.comp7_server_settings.Comp7Config — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Comp7Config._preprocessData (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7Config — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Comp7Config.defaults (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7Config — INHERITS → helpers.server_settings.SettingsBlock (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.Comp7Division — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Comp7Division._Comp7Division__compare (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7Division — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.Comp7RanksConfig — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Comp7RanksConfig._Comp7RanksConfig__dictDivisionsToComp7Divisions (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7RanksConfig — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Comp7RanksConfig._preprocessData (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7RanksConfig — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Comp7RanksConfig.defaults (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7RanksConfig — INHERITS → helpers.server_settings.SettingsBlock (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.Comp7RewardsConfig — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Comp7RewardsConfig.defaults (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7RewardsConfig — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Comp7RewardsConfig.getCosts (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7RewardsConfig — INHERITS → helpers.server_settings.SettingsBlock (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__onServerSettingsChanged (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__setInitValues (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__update (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__updateComp7 (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__updateComp7PrestigeRanks (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Comp7ServerSettings._Comp7ServerSettings__updateComp7Rewards (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Comp7ServerSettings.fini (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings — DECLARES_PROPERTY → comp7.helpers.comp7_server_settings.Comp7ServerSettings.comp7Config (Runtime property descriptor)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings — DECLARES_PROPERTY → comp7.helpers.comp7_server_settings.Comp7ServerSettings.comp7RanksConfig (Runtime property descriptor)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings — DECLARES_PROPERTY → comp7.helpers.comp7_server_settings.Comp7ServerSettings.comp7RewardsConfig (Runtime property descriptor)
- comp7.helpers.comp7_server_settings.Comp7ServerSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.EventManager — DECLARES_METHOD → comp7.helpers.comp7_server_settings.EventManager.clear (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.EventManager — DECLARES_METHOD → comp7.helpers.comp7_server_settings.EventManager.register (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.EventManager — DECLARES_PROPERTY → comp7.helpers.comp7_server_settings.EventManager.hasAnyListener (Runtime property descriptor)
- comp7.helpers.comp7_server_settings.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.Event — DECLARES_METHOD → comp7.helpers.comp7_server_settings.Event.clear (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.clear (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.getBattlesCount (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.getCredentials (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.getGuiCtx (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.getPeripheryName (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.getRegionCode (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.getServerSettings (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.isAccountComplete (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.setAccountComplete (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.setCredentials (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.setServerSettings (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.update (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_METHOD → comp7.helpers.comp7_server_settings.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_PROPERTY → comp7.helpers.comp7_server_settings.ILobbyContext.collectUiStats (Runtime property descriptor)
- comp7.helpers.comp7_server_settings.ILobbyContext — DECLARES_PROPERTY → comp7.helpers.comp7_server_settings.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- comp7.helpers.comp7_server_settings.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.helpers.comp7_server_settings._Comp7QualificationConfig — DECLARES_METHOD → comp7.helpers.comp7_server_settings._Comp7QualificationConfig.defaults (Runtime class dictionary)
- comp7.helpers.comp7_server_settings._Comp7QualificationConfig — INHERITS → helpers.server_settings.SettingsBlock (Runtime class __bases__)
- comp7.helpers.comp7_server_settings — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.helpers.comp7_server_settings — IMPORTS → BattleReplay (Runtime module namespace reference)
- comp7.helpers.comp7_server_settings — IMPORTS → copy (Runtime module namespace reference)
- comp7.helpers.comp7_server_settings — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.helpers.comp7_server_settings — IMPORTS → logging (Runtime module namespace reference)
- comp7.helpers.comp7_server_settings — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:17Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 72 relationships.
