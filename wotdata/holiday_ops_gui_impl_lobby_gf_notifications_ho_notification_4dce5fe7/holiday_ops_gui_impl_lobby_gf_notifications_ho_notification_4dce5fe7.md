# holiday_ops.gui.impl.lobby.gf_notifications.ho_notification runtime API

- Module: holiday_ops.gui.impl.lobby.gf_notifications.ho_notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:01Z
- Symbols: 114
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "DEFAULT_HANGAR_SCENE", 
    "FUNCTIONAL_FLAG", 
    "HONotification", 
    "IFriendServiceController", 
    "IGFNotificationsController", 
    "IHangarSpaceSwitchController", 
    "IHolidayOpsController", 
    "IPrbListener", 
    "NotificationBase", 
    "_isRandomPrbActive", 
    "absolute_import", 
    "createNavigationAction", 
    "createStylePreviewAction", 
    "dependency", 
    "g_currentPreviewVehicle"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.DEFAULT_HANGAR_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._canShowStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._navigateToNy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._showStylePreview

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification.currentHangarAcceptable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IGFNotificationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onBattleQueueStateUpdated", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IGFNotificationsController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IGFNotificationsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController.hangarSpaceUpdate

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_NotificationBase__updatePrebattleControls", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_closeNotificationCenter", 
    "_finalize", 
    "_getEvents", 
    "_getPayload", 
    "_isPopUp", 
    "_linkageData", 
    "_onLoading", 
    "_update", 
    "linkageData"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._closeNotificationCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._getPayload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase.linkageData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification._isRandomPrbActive

- Kind: function
- Signature: (prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.createNavigationAction

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.createStylePreviewAction

- Kind: function
- Signature: (style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._canShowStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._navigateToNy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._showStylePreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification.currentHangarAcceptable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IGFNotificationsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IGFNotificationsController.selectRandomBattle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IGFNotificationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHangarSpaceSwitchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.startPrbListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.stopPrbListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.prbDispatcher (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener.prbEntity (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._canNavigate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._getPayload (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase.linkageData (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.NotificationBase — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_notification — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:01Z | runtime_introspection | Read-only REPL inventory: 114 symbols and 112 relationships.
