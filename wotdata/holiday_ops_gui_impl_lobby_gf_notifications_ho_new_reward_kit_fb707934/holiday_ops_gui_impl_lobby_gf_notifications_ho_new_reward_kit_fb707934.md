# holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit runtime API

- Module: holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:01Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "HONewRewardKit", 
    "HONotification", 
    "HoNewRewardKitModel", 
    "IItemsCache", 
    "ILobbyContext", 
    "ILootBoxSystemController", 
    "NewYearLootBoxes", 
    "absolute_import", 
    "dependency", 
    "events_constants", 
    "g_eventBus", 
    "showLootBox"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_HONewRewardKit__itemsCache", 
    "_HONewRewardKit__lobbyContext", 
    "_HONewRewardKit__lootBoxesCtrl", 
    "_HONewRewardKit__onClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit._HONewRewardKit__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_HONotification__friendController", 
    "_HONotification__hangarSwitchController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canShowStyle", 
    "_finalize", 
    "_gfNotificationController", 
    "_hoController", 
    "_navigateToNy", 
    "_onLoading", 
    "_showStylePreview", 
    "_update", 
    "currentHangarAcceptable"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification._canShowStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification._navigateToNy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification._showStylePreview

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification.currentHangarAcceptable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getCategory", 
    "getIsButtonDisabled", 
    "getKitsCount", 
    "onClick", 
    "setCategory", 
    "setIsButtonDisabled", 
    "setKitsCount"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel.getCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel.getIsButtonDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel.getKitsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel.setCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel.setIsButtonDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel.setKitsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.NewYearLootBoxes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PREMIUM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.showLootBox

- Kind: function
- Signature: (lootBoxType)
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

- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit._HONewRewardKit__onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit._canNavigate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONewRewardKit — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification._canShowStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification._navigateToNy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification._showStylePreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification.currentHangarAcceptable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HONotification — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel.getCategory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel.getIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel.getKitsCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel.setCategory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel.setIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel.setKitsCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.HoNewRewardKitModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBox (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.isActive (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.setSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.useStats (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.eventNames (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit.NewYearLootBoxes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit — IMPORTS → gui.shared.events (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_new_reward_kit — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:01Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 94 relationships.
