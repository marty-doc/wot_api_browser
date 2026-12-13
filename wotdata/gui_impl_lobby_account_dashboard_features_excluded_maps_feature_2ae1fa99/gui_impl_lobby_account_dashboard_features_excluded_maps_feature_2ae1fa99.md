# gui.impl.lobby.account_dashboard.features.excluded_maps_feature runtime API

- Module: gui.impl.lobby.account_dashboard.features.excluded_maps_feature
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:00Z
- Symbols: 150
- Resources: 0

## Runtime symbols

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "AccountDashboardFeature", 
    "ArenaType", 
    "EMPTY_GEOMETRY_ID", 
    "ExcludedMapsFeature", 
    "FeatureItem", 
    "IGameSessionController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "MapModel", 
    "PREMIUM_TYPE", 
    "PremiumConfigs", 
    "RS_TIER", 
    "SlotStateEnum", 
    "WotPlusAccountDashboardWidgetLogger", 
    "_logger", 
    "buildSlotsMap", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_playerEvents", 
    "getExcludedMapsPromoData", 
    "logging", 
    "renewableSubscriptionsConfigSchema", 
    "replaceNoneKwargsModel", 
    "showMapsBlacklistView", 
    "time_utils", 
    "typing"
  ]
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.AccountDashboardFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EXCLUDED_MAPS_WIDGET", 
    "RESERVE_WIDGET", 
    "SUBSCRIPTION_WIDGET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.EMPTY_GEOMETRY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ExcludedMapsFeature__gameSession", 
    "_ExcludedMapsFeature__itemsCache", 
    "_ExcludedMapsFeature__lobbyContext", 
    "_ExcludedMapsFeature__onClick", 
    "_ExcludedMapsFeature__onPreferredMapsChanged", 
    "_ExcludedMapsFeature__onPremiumNotify", 
    "_ExcludedMapsFeature__onServerSettingsChanged", 
    "_ExcludedMapsFeature__onWotPlusChanged", 
    "_ExcludedMapsFeature__update", 
    "_ExcludedMapsFeature__wotPlus", 
    "_fillModel", 
    "_onConfigModelUpdated", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._ExcludedMapsFeature__onClick

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._ExcludedMapsFeature__onPreferredMapsChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._ExcludedMapsFeature__onPremiumNotify

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._ExcludedMapsFeature__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._ExcludedMapsFeature__onWotPlusChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._ExcludedMapsFeature__update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_fillModel", 
    "createPopOverContent", 
    "createToolTipContent", 
    "fill", 
    "finalize", 
    "getViewModel", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem.fill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext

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

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getCooldownEndTimeInSecs", 
    "getMapId", 
    "getSlotState", 
    "getSlotType", 
    "setCooldownEndTimeInSecs", 
    "setMapId", 
    "setSlotState", 
    "setSlotType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.getCooldownEndTimeInSecs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.getMapId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.getSlotState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.getSlotType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.setCooldownEndTimeInSecs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.setMapId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.setSlotState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.setSlotType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.PREMIUM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.PREMIUM_TYPE"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.PREMIUM_TYPE"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.PremiumConfigs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.RS_TIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.SlotStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLED", 
    "EMPTY", 
    "SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.WotPlusAccountDashboardWidgetLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "logWidgetClickEvent"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger", 
    "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
  ]
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.WotPlusAccountDashboardWidgetLogger.logWidgetClickEvent

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.excluded_maps_feature.WotPlusAccountDashboardWidgetLogger"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature._logger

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

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.buildSlotsMap

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.getExcludedMapsPromoData

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.renewableSubscriptionsConfigSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.account_dashboard.features.excluded_maps_feature.showMapsBlacklistView

- Kind: function
- Signature: ()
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

- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.AccountDashboardFeature — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._ExcludedMapsFeature__onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._ExcludedMapsFeature__onPreferredMapsChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._ExcludedMapsFeature__onPremiumNotify (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._ExcludedMapsFeature__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._ExcludedMapsFeature__onWotPlusChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._ExcludedMapsFeature__update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ExcludedMapsFeature — INHERITS → gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem.fill (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.FeatureItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel._initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.getCooldownEndTimeInSecs (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.getMapId (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.getSlotState (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.getSlotType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.setCooldownEndTimeInSecs (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.setMapId (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.setSlotState (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel.setSlotType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.MapModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.PREMIUM_TYPE — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.PREMIUM_TYPE — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.PremiumConfigs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.SlotStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.WotPlusAccountDashboardWidgetLogger — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.excluded_maps_feature.WotPlusAccountDashboardWidgetLogger.logWidgetClickEvent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.WotPlusAccountDashboardWidgetLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature.WotPlusAccountDashboardWidgetLogger — INHERITS → uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature — EXPOSES_RUNTIME_INSTANCE → renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature — IMPORTS → ArenaType (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.excluded_maps_feature — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:16Z | runtime_introspection | Read-only REPL inventory: 150 symbols and 148 relationships.
