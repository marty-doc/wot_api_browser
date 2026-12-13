# gui.game_control.event_battles_controller runtime API

- Module: gui.game_control.event_battles_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:45Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### gui.game_control.event_battles_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "Event", 
    "EventBattlesController", 
    "IEventBattlesController", 
    "ILobbyContext", 
    "Notifiable", 
    "SeasonProvider", 
    "SimpleNotifier", 
    "absolute_import", 
    "dependency", 
    "time_utils", 
    "typing"
  ]
}

### gui.game_control.event_battles_controller.EventBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_EventBattlesController__clear", 
    "_EventBattlesController__getTimer", 
    "_EventBattlesController__lobbyContext", 
    "_EventBattlesController__onServerSettingsChanged", 
    "_EventBattlesController__resetTimer", 
    "_EventBattlesController__timerUpdate", 
    "_EventBattlesController__updateEventBattlesSettings", 
    "fini", 
    "getConfig", 
    "getModeSettings", 
    "init", 
    "isAvailable", 
    "isEnabled", 
    "isFrozen", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected"
  ], 
  "bases": [
    "skeletons.gui.game_control.IEventBattlesController", 
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.game_control.season_provider.SeasonProvider"
  ]
}

### gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__getTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__resetTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__updateEventBattlesSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.EventBattlesController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.EventBattlesController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.EventBattlesController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.EventBattlesController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.EventBattlesController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.EventBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.EventBattlesController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.EventBattlesController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.EventBattlesController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.EventBattlesController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.EventBattlesController"
}

### gui.game_control.event_battles_controller.IEventBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getConfig", 
    "isAvailable", 
    "isEnabled", 
    "isFrozen", 
    "onPrimeTimeStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.game_control.event_battles_controller.IEventBattlesController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.IEventBattlesController"
}

### gui.game_control.event_battles_controller.IEventBattlesController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.IEventBattlesController"
}

### gui.game_control.event_battles_controller.IEventBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.IEventBattlesController"
}

### gui.game_control.event_battles_controller.IEventBattlesController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.IEventBattlesController"
}

### gui.game_control.event_battles_controller.ILobbyContext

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

### gui.game_control.event_battles_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.ILobbyContext"
}

### gui.game_control.event_battles_controller.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.event_battles_controller.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.Notifiable"
}

### gui.game_control.event_battles_controller.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.Notifiable"
}

### gui.game_control.event_battles_controller.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.Notifiable"
}

### gui.game_control.event_battles_controller.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.Notifiable"
}

### gui.game_control.event_battles_controller.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.Notifiable"
}

### gui.game_control.event_battles_controller.SeasonProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_ALERT_DATA_CLASS", 
    "_PERIOD_INFO_CLASS", 
    "_SeasonProvider__connectionMgr", 
    "_SeasonProvider__getNow", 
    "_SeasonProvider__getSeasonSettings", 
    "_createSeason", 
    "_getAlertBlockData", 
    "_getAllPeripheryIDs", 
    "_getHostList", 
    "_hasPrimeStatusServer", 
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getMinNonZeroPrimeDelta", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "isAvailable", 
    "isBattlesPossible", 
    "isFrozen", 
    "isInPrimeTime", 
    "isNotSet", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.game_control.event_battles_controller.SeasonProvider._SeasonProvider__getNow

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider._SeasonProvider__getSeasonSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider._getAlertBlockData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider._getAllPeripheryIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider._getHostList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider._hasPrimeStatusServer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getMinNonZeroPrimeDelta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SeasonProvider"
}

### gui.game_control.event_battles_controller.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.game_control.event_battles_controller.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.event_battles_controller.SimpleNotifier"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__clear (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__getTimer (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__resetTimer (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__timerUpdate (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController._EventBattlesController__updateEventBattlesSettings (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController.fini (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController.getConfig (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController.getModeSettings (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController.init (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController.isAvailable (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController.isEnabled (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController.isFrozen (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.EventBattlesController.onDisconnected (Runtime class dictionary)
- gui.game_control.event_battles_controller.EventBattlesController — INHERITS → gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- gui.game_control.event_battles_controller.EventBattlesController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.event_battles_controller.EventBattlesController — INHERITS → skeletons.gui.game_control.IEventBattlesController (Runtime class __bases__)
- gui.game_control.event_battles_controller.IEventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.IEventBattlesController.getConfig (Runtime class dictionary)
- gui.game_control.event_battles_controller.IEventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.IEventBattlesController.isAvailable (Runtime class dictionary)
- gui.game_control.event_battles_controller.IEventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.IEventBattlesController.isEnabled (Runtime class dictionary)
- gui.game_control.event_battles_controller.IEventBattlesController — DECLARES_METHOD → gui.game_control.event_battles_controller.IEventBattlesController.isFrozen (Runtime class dictionary)
- gui.game_control.event_battles_controller.IEventBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.event_battles_controller.IEventBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.event_battles_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.event_battles_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.event_battles_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.event_battles_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.event_battles_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.event_battles_controller.Notifiable — DECLARES_METHOD → gui.game_control.event_battles_controller.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.event_battles_controller.Notifiable — DECLARES_METHOD → gui.game_control.event_battles_controller.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.event_battles_controller.Notifiable — DECLARES_METHOD → gui.game_control.event_battles_controller.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.event_battles_controller.Notifiable — DECLARES_METHOD → gui.game_control.event_battles_controller.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.event_battles_controller.Notifiable — DECLARES_METHOD → gui.game_control.event_battles_controller.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.event_battles_controller.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider._createSeason (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider._getHostList (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getAllSeasons (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getNextSeason (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getSeason (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.getTimer (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.hasAnySeason (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.isAvailable (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.isFrozen (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.isNotSet (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — DECLARES_METHOD → gui.game_control.event_battles_controller.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.event_battles_controller.SeasonProvider — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.event_battles_controller.SimpleNotifier — DECLARES_METHOD → gui.game_control.event_battles_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.event_battles_controller.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.event_battles_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.event_battles_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.event_battles_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_control.event_battles_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:45Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 109 relationships.
