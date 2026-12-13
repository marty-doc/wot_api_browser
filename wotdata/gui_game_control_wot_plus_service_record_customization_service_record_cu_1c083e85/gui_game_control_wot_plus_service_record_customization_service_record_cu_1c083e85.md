# gui.game_control.wot_plus.service_record_customization.service_record_customization runtime API

- Module: gui.game_control.wot_plus.service_record_customization.service_record_customization
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:57Z
- Symbols: 122
- Resources: 0

## Runtime symbols

### gui.game_control.wot_plus.service_record_customization.service_record_customization

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BigWorld", 
    "CachePrefetchResult", 
    "CacheStates", 
    "CdnResourcesCacheManager", 
    "IWotPlusController", 
    "LocalResourceCacheManager", 
    "PluginResult", 
    "Processor", 
    "ServiceRecordAssetManager", 
    "ServiceRecordProcessor", 
    "SyncValidator", 
    "_AssetExistenceValidator", 
    "_HasWotPlusValidator", 
    "_IsSRCustomizationEnabledValidator", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "dependency", 
    "logging", 
    "makeError", 
    "makeSuccess", 
    "partial", 
    "typing"
  ]
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CachePrefetchResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "BUSY", 
    "CACHE_SYNC_TIMEOUT", 
    "CLOSED", 
    "FAIL", 
    "MGR_SYNC_TIMEOUT", 
    "RESTART", 
    "SUCCESS", 
    "WRONG_CONFIG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CacheStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "INITIALIZED", 
    "SYNCED", 
    "SYNCING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_CDN_CACHE_DIR", 
    "_CDN_WORKERS", 
    "_REQUEST_TIMEOUT", 
    "_createCache", 
    "getBackground", 
    "getBackgrounds", 
    "getConfigModel", 
    "getDownloadedBackgroundIDs", 
    "getDownloadedBackgrounds", 
    "getDownloadedRibbonIDs", 
    "getDownloadedRibbons", 
    "getRibbon", 
    "getRibbons", 
    "isCacheReady", 
    "registerCaller"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCacheManager", 
    "gui.game_control.wot_plus.service_record_customization.IResourceCacheManager"
  ]
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getBackground

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getConfigModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedBackgroundIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedRibbonIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getRibbon

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.isCacheReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.registerCaller

- Kind: method
- Signature: (self, caller, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController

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

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_createCache", 
    "getBackground", 
    "getBackgrounds", 
    "getConfigModel", 
    "getDownloadedBackgroundIDs", 
    "getDownloadedBackgrounds", 
    "getDownloadedRibbonIDs", 
    "getDownloadedRibbons", 
    "getRibbon", 
    "getRibbons", 
    "isCacheReady", 
    "isSynced", 
    "isSyncing", 
    "registerCaller", 
    "sync"
  ], 
  "bases": [
    "gui.game_control.wot_plus.service_record_customization.IResourceCacheManager"
  ]
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getBackground

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getConfigModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedBackgroundIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedRibbonIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getRibbon

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.isCacheReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.registerCaller

- Kind: method
- Signature: (self, caller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.sync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PluginResult(success, errorMsg, ctx)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "errorMsg", 
    "success"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PluginResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PluginResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult.errorMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult.success

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_onSyncFinished", 
    "clear", 
    "getBackground", 
    "getDownloadedBackgroundIDs", 
    "getDownloadedBackgrounds", 
    "getDownloadedRibbonIDs", 
    "getDownloadedRibbons", 
    "getRibbon", 
    "init", 
    "isSyncing", 
    "isUsingOfflineMode", 
    "sync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager._onSyncFinished

- Kind: method
- Signature: (self, callback, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getBackground

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedBackgroundIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedRibbonIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getRibbon

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.isSyncing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.isUsingOfflineMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.sync

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_request", 
    "_wotPlusCtrl"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordProcessor"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ProcessorPlugin"
  ]
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization._AssetExistenceValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization._AssetExistenceValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization._AssetExistenceValidator"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization._HasWotPlusValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate", 
    "_wotPlusCtrl"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization._HasWotPlusValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization._HasWotPlusValidator"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization._IsSRCustomizationEnabledValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate", 
    "_wotPlusCtrl"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization._IsSRCustomizationEnabledValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.service_record_customization._IsSRCustomizationEnabledValidator"
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization._logger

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

### gui.game_control.wot_plus.service_record_customization.service_record_customization.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.makeError

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.makeSuccess

- Kind: function
- Signature: (**kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.wot_plus.service_record_customization.service_record_customization.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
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

- gui.game_control.wot_plus.service_record_customization.service_record_customization.CachePrefetchResult — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CacheStates — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager._createCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getBackground (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getConfigModel (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedBackgroundIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedRibbonIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getDownloadedRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getRibbon (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.getRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.isCacheReady (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager.registerCaller (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager — INHERITS → gui.game_control.wot_plus.service_record_customization.IResourceCacheManager (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.CdnResourcesCacheManager — INHERITS → web.cache.web_cache.BaseExternalCacheManager (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getState (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getTier (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager._createCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getBackground (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getConfigModel (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedBackgroundIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedRibbonIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getDownloadedRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getRibbon (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.getRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.isCacheReady (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.isSynced (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.registerCaller (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.sync (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — DECLARES_PROPERTY → gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager.isSyncing (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.LocalResourceCacheManager — INHERITS → gui.game_control.wot_plus.service_record_customization.IResourceCacheManager (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult._asdict (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult._make (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult._replace (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult — DECLARES_PROPERTY → gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult.ctx (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult — DECLARES_PROPERTY → gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult.errorMsg (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult — DECLARES_PROPERTY → gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult.success (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.PluginResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._Processor__confirm (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._Processor__validate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._errorHandler (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._getResCodeHandler (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._request (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._response (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor._successHandler (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.addPlugin (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.addPlugins (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.getPluginsByType (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor.request (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager._onSyncFinished (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.clear (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getBackground (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedBackgroundIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedRibbonIDs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getDownloadedRibbons (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.getRibbon (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.init (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.isSyncing (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.isUsingOfflineMode (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager.sync (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordAssetManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordProcessor — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordProcessor._request (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.ServiceRecordProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator._validate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator.validate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.SyncValidator — INHERITS → gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization._AssetExistenceValidator — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization._AssetExistenceValidator._validate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization._AssetExistenceValidator — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization._HasWotPlusValidator — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization._HasWotPlusValidator._validate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization._HasWotPlusValidator — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization._IsSRCustomizationEnabledValidator — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.service_record_customization._IsSRCustomizationEnabledValidator._validate (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.service_record_customization._IsSRCustomizationEnabledValidator — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.service_record_customization — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wot_plus.service_record_customization.service_record_customization — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.service_record_customization — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.service_record_customization — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.service_record_customization — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:57Z | runtime_introspection | Read-only REPL inventory: 122 symbols and 123 relationships.
