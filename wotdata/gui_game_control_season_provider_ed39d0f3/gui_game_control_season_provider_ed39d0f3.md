# gui.game_control.season_provider runtime API

- Module: gui.game_control.season_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:10Z
- Symbols: 165
- Resources: 0

## Runtime symbols

### gui.game_control.season_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "AlertData", 
    "EventInfoModel", 
    "GameSeason", 
    "HOST_AVAILABILITY", 
    "IConnectionManager", 
    "ISeasonProvider", 
    "PERIOD_TO_STANDALONE", 
    "PeriodInfo", 
    "PeriodType", 
    "PrimeTime", 
    "PrimeTimeStatus", 
    "SeasonProvider", 
    "absolute_import", 
    "collapseIntervals", 
    "defaultdict", 
    "dependency", 
    "findFirst", 
    "first", 
    "g_preDefinedHosts", 
    "itemgetter", 
    "iteritems", 
    "itervalues", 
    "season_common", 
    "time_utils", 
    "typing", 
    "viewitems"
  ]
}

### gui.game_control.season_provider.AlertData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_PERIOD_TYPES_PRIME_ALERT", 
    "_PERIOD_TYPES_WITH_BUTTON", 
    "_RES_REASON_ROOT", 
    "_RES_ROOT", 
    "_getAlertLabel", 
    "_getAlertLabelParams", 
    "_getTooltip", 
    "additionalText", 
    "alertIcon", 
    "asDict", 
    "bgVisible", 
    "buttonIcon", 
    "buttonLabel", 
    "buttonTooltip", 
    "buttonVisible", 
    "construct", 
    "constructForVehicle", 
    "isSimpleTooltip", 
    "packCallbacks", 
    "popoverAlias", 
    "shadowFilterVisible", 
    "state", 
    "statusText", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.AlertData._getAlertLabel

- Kind: method
- Signature: (cls, periodInfo, serverShortName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.AlertData"
}

### gui.game_control.season_provider.AlertData._getAlertLabelParams

- Kind: method
- Signature: (cls, periodInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.AlertData"
}

### gui.game_control.season_provider.AlertData._getTooltip

- Kind: method
- Signature: (cls, periodInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.AlertData"
}

### gui.game_control.season_provider.AlertData.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.AlertData"
}

### gui.game_control.season_provider.AlertData.construct

- Kind: method
- Signature: (cls, periodInfo, serverShortName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.AlertData"
}

### gui.game_control.season_provider.AlertData.constructForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.AlertData"
}

### gui.game_control.season_provider.AlertData.packCallbacks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.AlertData"
}

### gui.game_control.season_provider.EventInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.EventInfoModel._getActiveDateTimeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

### gui.game_control.season_provider.EventInfoModel._getDailyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

### gui.game_control.season_provider.EventInfoModel._getDateTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

### gui.game_control.season_provider.EventInfoModel._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

### gui.game_control.season_provider.EventInfoModel._getTillTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

### gui.game_control.season_provider.EventInfoModel._getWeeklyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

### gui.game_control.season_provider.EventInfoModel.getDailyProgressResetTimeDelta

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

### gui.game_control.season_provider.EventInfoModel.getTimerMsg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

### gui.game_control.season_provider.GameSeason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_buildCycle", 
    "_buildCycles", 
    "getAllCycles", 
    "getCycleEndDate", 
    "getCycleID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getCycleStartDate", 
    "getEndDate", 
    "getFirstCycleInfo", 
    "getLastActiveCycleID", 
    "getLastActiveCycleInfo", 
    "getLastCycleInfo", 
    "getNextByTimeCycle", 
    "getNextCycleInfo", 
    "getNumber", 
    "getPassedCyclesNumber", 
    "getPreannounceStartDate", 
    "getSeasonID", 
    "getStartDate", 
    "getUserName", 
    "hasActiveCycle", 
    "hasTentativeDates", 
    "isLastCycle", 
    "isSingleCycleSeason"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.GameSeason._buildCycle

- Kind: method
- Signature: (self, idx, status, start, end, number, announceOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason._buildCycles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getAllCycles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getCycleEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getCycleOrdinalNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getCycleStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getFirstCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getLastActiveCycleID

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getLastActiveCycleInfo

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getLastCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getNextByTimeCycle

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getNextCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getPassedCyclesNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getPreannounceStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.hasActiveCycle

- Kind: method
- Signature: (self, now)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.hasTentativeDates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.isLastCycle

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.GameSeason.isSingleCycleSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

### gui.game_control.season_provider.HOST_AVAILABILITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IGNORED", 
    "NOT_AVAILABLE", 
    "NOT_RECOMMENDED", 
    "RECOMMENDED", 
    "REQUESTED", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

### gui.game_control.season_provider.ISeasonProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getModeSettings", 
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
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.ISeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.ISeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

### gui.game_control.season_provider.PeriodInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_PeriodInfo__addBorderTechName", 
    "_PeriodInfo__buildDates", 
    "_PeriodInfo__buildDeltas", 
    "_PeriodInfo__buildNames", 
    "borders", 
    "cycleBorderLeft", 
    "cycleBorderRight", 
    "defaultDeltaFormatter", 
    "getVO", 
    "leftCycleBorder", 
    "leftSeasonBorder", 
    "now", 
    "periodType", 
    "primeDelta", 
    "rightCycleBorder", 
    "rightSeasonBorder", 
    "seasonBorderLeft", 
    "seasonBorderRight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.PeriodInfo._PeriodInfo__addBorderTechName

- Kind: method
- Signature: (self, border, techName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

### gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildDates

- Kind: method
- Signature: (self, result, timeFormatter, dateFormatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

### gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildDeltas

- Kind: method
- Signature: (self, result, deltaFormatter, bordersDeltas)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

### gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

### gui.game_control.season_provider.PeriodInfo.defaultDeltaFormatter

- Kind: method
- Signature: (resRoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

### gui.game_control.season_provider.PeriodInfo.getVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

### gui.game_control.season_provider.PeriodInfo.leftCycleBorder

- Kind: method
- Signature: (cycle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

### gui.game_control.season_provider.PeriodInfo.leftSeasonBorder

- Kind: method
- Signature: (season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

### gui.game_control.season_provider.PeriodInfo.rightCycleBorder

- Kind: method
- Signature: (cycle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

### gui.game_control.season_provider.PeriodInfo.rightSeasonBorder

- Kind: method
- Signature: (season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

### gui.game_control.season_provider.PeriodType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.season_provider.PrimeTime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getAvailability", 
    "getNextPeriodStart", 
    "getPeriodsActiveForTime", 
    "getPeriodsBetween", 
    "hasAnyPeriods"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.PrimeTime.getAvailability

- Kind: method
- Signature: (self, forTime, cycleEnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PrimeTime"
}

### gui.game_control.season_provider.PrimeTime.getNextPeriodStart

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PrimeTime"
}

### gui.game_control.season_provider.PrimeTime.getPeriodsActiveForTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PrimeTime"
}

### gui.game_control.season_provider.PrimeTime.getPeriodsBetween

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PrimeTime"
}

### gui.game_control.season_provider.PrimeTime.hasAnyPeriods

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.PrimeTime"
}

### gui.game_control.season_provider.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.season_provider.SeasonProvider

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

### gui.game_control.season_provider.SeasonProvider._SeasonProvider__getNow

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider._SeasonProvider__getSeasonSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider._getAlertBlockData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider._getAllPeripheryIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider._getHostList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider._hasPrimeStatusServer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getMinNonZeroPrimeDelta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.SeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

### gui.game_control.season_provider.collapseIntervals

- Kind: function
- Signature: (sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.season_provider.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.game_control.season_provider.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.season_provider.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.season_provider.g_preDefinedHosts

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

### gui.game_control.season_provider.itemgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.season_provider.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.season_provider.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.season_provider.viewitems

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

- gui.game_control.season_provider.AlertData — DECLARES_METHOD → gui.game_control.season_provider.AlertData._getAlertLabel (Runtime class dictionary)
- gui.game_control.season_provider.AlertData — DECLARES_METHOD → gui.game_control.season_provider.AlertData._getAlertLabelParams (Runtime class dictionary)
- gui.game_control.season_provider.AlertData — DECLARES_METHOD → gui.game_control.season_provider.AlertData._getTooltip (Runtime class dictionary)
- gui.game_control.season_provider.AlertData — DECLARES_METHOD → gui.game_control.season_provider.AlertData.asDict (Runtime class dictionary)
- gui.game_control.season_provider.AlertData — DECLARES_METHOD → gui.game_control.season_provider.AlertData.construct (Runtime class dictionary)
- gui.game_control.season_provider.AlertData — DECLARES_METHOD → gui.game_control.season_provider.AlertData.constructForVehicle (Runtime class dictionary)
- gui.game_control.season_provider.AlertData — DECLARES_METHOD → gui.game_control.season_provider.AlertData.packCallbacks (Runtime class dictionary)
- gui.game_control.season_provider.AlertData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel._getStatus (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — DECLARES_METHOD → gui.game_control.season_provider.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason._buildCycle (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason._buildCycles (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getAllCycles (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getCycleEndDate (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getCycleID (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getCycleOrdinalNumber (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getCycleStartDate (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getEndDate (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getFirstCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getLastActiveCycleID (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getLastActiveCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getLastCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getNextByTimeCycle (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getNextCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getNumber (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getPassedCyclesNumber (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getPreannounceStartDate (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getSeasonID (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getStartDate (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.getUserName (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.hasActiveCycle (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.hasTentativeDates (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.isLastCycle (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — DECLARES_METHOD → gui.game_control.season_provider.GameSeason.isSingleCycleSeason (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.HOST_AVAILABILITY — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.disconnect (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.isConnected (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_METHOD → gui.game_control.season_provider.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.areaID (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.databaseID (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.loginName (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — DECLARES_PROPERTY → gui.game_control.season_provider.IConnectionManager.url (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getAllSeasons (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getCurrentSeason (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getModeSettings (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getNextSeason (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getPeriodInfo (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getPreviousSeason (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getPrimeTimes (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getSeason (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.getTimer (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.hasAnySeason (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.isAvailable (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.isBattlesPossible (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.isFrozen (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.isInPrimeTime (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.isNotSet (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.ISeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo._PeriodInfo__addBorderTechName (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildDates (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildDeltas (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildNames (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo.defaultDeltaFormatter (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo.getVO (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo.leftCycleBorder (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo.leftSeasonBorder (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo.rightCycleBorder (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — DECLARES_METHOD → gui.game_control.season_provider.PeriodInfo.rightSeasonBorder (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.PeriodType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.season_provider.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.season_provider.PrimeTime — DECLARES_METHOD → gui.game_control.season_provider.PrimeTime.getAvailability (Runtime class dictionary)
- gui.game_control.season_provider.PrimeTime — DECLARES_METHOD → gui.game_control.season_provider.PrimeTime.getNextPeriodStart (Runtime class dictionary)
- gui.game_control.season_provider.PrimeTime — DECLARES_METHOD → gui.game_control.season_provider.PrimeTime.getPeriodsActiveForTime (Runtime class dictionary)
- gui.game_control.season_provider.PrimeTime — DECLARES_METHOD → gui.game_control.season_provider.PrimeTime.getPeriodsBetween (Runtime class dictionary)
- gui.game_control.season_provider.PrimeTime — DECLARES_METHOD → gui.game_control.season_provider.PrimeTime.hasAnyPeriods (Runtime class dictionary)
- gui.game_control.season_provider.PrimeTime — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider._createSeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider._getHostList (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getAllSeasons (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getNextSeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getSeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.getTimer (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.hasAnySeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.isAvailable (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.isFrozen (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.isNotSet (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — DECLARES_METHOD → gui.game_control.season_provider.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.season_provider.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.game_control.season_provider.itemgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.game_control.season_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.season_provider — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_control.season_provider — IMPORTS → season_common (Runtime module namespace reference)
- gui.game_control.season_provider — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:53Z | runtime_introspection | Read-only REPL inventory: 165 symbols and 162 relationships.
