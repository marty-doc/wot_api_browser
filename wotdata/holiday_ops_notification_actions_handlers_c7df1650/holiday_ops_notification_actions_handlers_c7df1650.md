# holiday_ops.notification.actions_handlers runtime API

- Module: holiday_ops.notification.actions_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:23Z
- Symbols: 185
- Resources: 0

## Runtime symbols

### holiday_ops.notification.actions_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ActionHandler", 
    "FUNCTIONAL_FLAG", 
    "HOGiftMachineAvailableHandler", 
    "HOMarketplaceAvailableHandler", 
    "HOObjects", 
    "HolidayOpsNavigation", 
    "ICustomizationService", 
    "IFriendServiceController", 
    "IGFNotificationsController", 
    "IGiftMachineController", 
    "IHolidayOpsController", 
    "IPrbListener", 
    "NOTIFICATION_TYPE", 
    "NavigationDisabledActionHandler", 
    "absolute_import", 
    "createNavigationAction", 
    "dependency", 
    "getInstantlyFlag", 
    "isAcceptableState", 
    "showHangar", 
    "switchHolidayOpsView"
  ]
}

### holiday_ops.notification.actions_handlers.ActionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.actions_handlers.ActionHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ActionHandler"
}

### holiday_ops.notification.actions_handlers.ActionHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ActionHandler"
}

### holiday_ops.notification.actions_handlers.ActionHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ActionHandler"
}

### holiday_ops.notification.actions_handlers.FUNCTIONAL_FLAG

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

### holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_HOGiftMachineAvailableHandler__friendController", 
    "_HOGiftMachineAvailableHandler__gfNotificationController", 
    "_HOGiftMachineAvailableHandler__giftMachineCtrl", 
    "_HOGiftMachineAvailableHandler__hoController", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler"
}

### holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler"
}

### holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler"
}

### holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HOMarketplaceAvailableHandler__friendController", 
    "_HOMarketplaceAvailableHandler__gfNotificationController", 
    "_HOMarketplaceAvailableHandler__hoController", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler"
}

### holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler"
}

### holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler"
}

### holiday_ops.notification.actions_handlers.HOObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_navigationState", 
    "clear", 
    "closeMainViewInProcess", 
    "getCurrentMenuName", 
    "getCurrentObject", 
    "getNavigationState", 
    "onVSEObjectChanged", 
    "setCurrentMenuName", 
    "setObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.HolidayOpsNavigation"
}

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation.closeMainViewInProcess

- Kind: method
- Signature: (cls, isClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.HolidayOpsNavigation"
}

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation.getCurrentMenuName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.HolidayOpsNavigation"
}

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation.getCurrentObject

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.HolidayOpsNavigation"
}

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation.getNavigationState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.HolidayOpsNavigation"
}

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation.setCurrentMenuName

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.HolidayOpsNavigation"
}

### holiday_ops.notification.actions_handlers.HolidayOpsNavigation.setObject

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.HolidayOpsNavigation"
}

### holiday_ops.notification.actions_handlers.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.actions_handlers.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.ICustomizationService"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController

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

### holiday_ops.notification.actions_handlers.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IFriendServiceController"
}

### holiday_ops.notification.actions_handlers.IGFNotificationsController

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

### holiday_ops.notification.actions_handlers.IGFNotificationsController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IGFNotificationsController"
}

### holiday_ops.notification.actions_handlers.IGiftMachineController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "canApplyCoin", 
    "canRedButtonPress", 
    "canSkipAnim", 
    "getLootListInfo", 
    "goToBuyState", 
    "isBuyCoinVisited", 
    "isBuyingCoinsAvailable", 
    "isEnable", 
    "isGiftMachineBusy", 
    "machineState", 
    "onBuyStateChanged", 
    "onGoToBuyTokens", 
    "onLootListInfoUpdated", 
    "onLootListInfoWindowStateChanged", 
    "onRedButtonPress", 
    "onRedButtonStateChanged", 
    "onSkipAnimStateChanged", 
    "setInRequestState", 
    "setMachineState", 
    "updateGiftMachineBusyStatus"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.notification.actions_handlers.IGiftMachineController.canApplyCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

### holiday_ops.notification.actions_handlers.IGiftMachineController.canRedButtonPress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

### holiday_ops.notification.actions_handlers.IGiftMachineController.canSkipAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

### holiday_ops.notification.actions_handlers.IGiftMachineController.getLootListInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

### holiday_ops.notification.actions_handlers.IGiftMachineController.goToBuyState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

### holiday_ops.notification.actions_handlers.IGiftMachineController.isBuyCoinVisited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

### holiday_ops.notification.actions_handlers.IGiftMachineController.isBuyingCoinsAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

### holiday_ops.notification.actions_handlers.IGiftMachineController.isEnable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

### holiday_ops.notification.actions_handlers.IGiftMachineController.isGiftMachineBusy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

### holiday_ops.notification.actions_handlers.IGiftMachineController.machineState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

### holiday_ops.notification.actions_handlers.IGiftMachineController.setInRequestState

- Kind: method
- Signature: (self, isInRequest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

### holiday_ops.notification.actions_handlers.IGiftMachineController.setMachineState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

### holiday_ops.notification.actions_handlers.IGiftMachineController.updateGiftMachineBusyStatus

- Kind: method
- Signature: (self, isBusy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IGiftMachineController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController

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

### holiday_ops.notification.actions_handlers.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IHolidayOpsController"
}

### holiday_ops.notification.actions_handlers.IPrbListener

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

### holiday_ops.notification.actions_handlers.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IPrbListener"
}

### holiday_ops.notification.actions_handlers.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.IPrbListener"
}

### holiday_ops.notification.actions_handlers.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IPrbListener"
}

### holiday_ops.notification.actions_handlers.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.IPrbListener"
}

### holiday_ops.notification.actions_handlers.NOTIFICATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_NavigationDisabledActionHandler__showMessage", 
    "_canNavigate", 
    "doAction", 
    "handleAction", 
    "prbDispatcher"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler"
}

### holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler"
}

### holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler"
}

### holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler"
}

### holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler"
}

### holiday_ops.notification.actions_handlers.createNavigationAction

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.notification.actions_handlers.getInstantlyFlag

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.notification.actions_handlers.isAcceptableState

- Kind: function
- Signature: (prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.notification.actions_handlers.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.notification.actions_handlers.switchHolidayOpsView

- Kind: function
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

- holiday_ops.notification.actions_handlers.ActionHandler — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ActionHandler.getActions (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ActionHandler — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ActionHandler.getNotType (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ActionHandler — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ActionHandler.handleAction (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ActionHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler — DECLARES_METHOD → holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler.getActions (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler — DECLARES_METHOD → holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler.getNotType (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler — DECLARES_METHOD → holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler.handleAction (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.HOGiftMachineAvailableHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler — DECLARES_METHOD → holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler.getActions (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler — DECLARES_METHOD → holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler.getNotType (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler — DECLARES_METHOD → holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler.handleAction (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.HOMarketplaceAvailableHandler — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.HOObjects — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.notification.actions_handlers.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.notification.actions_handlers.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.notification.actions_handlers.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.notification.actions_handlers.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.notification.actions_handlers.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.notification.actions_handlers.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.notification.actions_handlers.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.HolidayOpsNavigation — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.buyItems (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.closeCustomization (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.createCtx (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.destroyCtx (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.fini (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getCamouflages (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getCtx (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getHightlighter (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getItemByCD (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getItemByID (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getItems (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getPaints (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getStyles (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.highlightRegions (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.init (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.selectRegions (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.sellItem (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.setDOFparams (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.showCustomization (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.startHighlighter (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_METHOD → holiday_ops.notification.actions_handlers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.ICustomizationService — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.IGFNotificationsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IGFNotificationsController.selectRandomBattle (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IGFNotificationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.IGiftMachineController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IGiftMachineController.getLootListInfo (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IGiftMachineController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IGiftMachineController.goToBuyState (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IGiftMachineController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IGiftMachineController.setInRequestState (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IGiftMachineController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IGiftMachineController.setMachineState (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IGiftMachineController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IGiftMachineController.updateGiftMachineBusyStatus (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IGiftMachineController.canApplyCoin (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IGiftMachineController.canRedButtonPress (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IGiftMachineController.canSkipAnim (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IGiftMachineController.isBuyCoinVisited (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IGiftMachineController.isBuyingCoinsAvailable (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IGiftMachineController.isEnable (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IGiftMachineController.isGiftMachineBusy (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IGiftMachineController.machineState (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IGiftMachineController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.IPrbListener — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IPrbListener.startPrbListening (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IPrbListener — DECLARES_METHOD → holiday_ops.notification.actions_handlers.IPrbListener.stopPrbListening (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.IPrbListener — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IPrbListener.prbDispatcher (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IPrbListener — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.IPrbListener.prbEntity (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler.doAction (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler.handleAction (Runtime class dictionary)
- holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_PROPERTY → holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher (Runtime property descriptor)
- holiday_ops.notification.actions_handlers.NavigationDisabledActionHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- holiday_ops.notification.actions_handlers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:23Z | runtime_introspection | Read-only REPL inventory: 185 symbols and 182 relationships.
