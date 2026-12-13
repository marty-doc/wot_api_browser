# holiday_ops.requester runtime API

- Module: holiday_ops.requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:24Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### holiday_ops.requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "CurrentHOConstants", 
    "CurrentToyInfo", 
    "FriendHangarDataKeys", 
    "FriendRequester", 
    "HORequester", 
    "HolidayOpsToy", 
    "IFriendServiceController", 
    "IItemsCache", 
    "INVALID_TOY_ID", 
    "SoftException", 
    "SyncDataKeys", 
    "YEARS", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "typing", 
    "viewitems"
  ]
}

### holiday_ops.requester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### holiday_ops.requester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.AbstractSyncDataRequester"
}

### holiday_ops.requester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.AbstractSyncDataRequester"
}

### holiday_ops.requester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.AbstractSyncDataRequester"
}

### holiday_ops.requester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.AbstractSyncDataRequester"
}

### holiday_ops.requester.CurrentHOConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.requester.CurrentToyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COLLECTION_NAME", 
    "_CurrentToyInfo__sortPriority", 
    "getSortPriority", 
    "getToyObject"
  ], 
  "bases": [
    "holiday_ops.toy_info._BackportToyInfo"
  ]
}

### holiday_ops.requester.CurrentToyInfo.getSortPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.CurrentToyInfo"
}

### holiday_ops.requester.CurrentToyInfo.getToyObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.CurrentToyInfo"
}

### holiday_ops.requester.FriendHangarDataKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ATM_LEVEL", 
    "ATM_POINTS", 
    "CUSTOMIZATION_OBJECTS", 
    "HANGAR_NAME", 
    "RESOURCES", 
    "RESOURCES_COOLDOWN", 
    "TOKENS", 
    "TOY_SLOTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.requester.FriendRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_FriendRequester__friendHangarState", 
    "_FriendRequester__friendService", 
    "getAtmPoints", 
    "getChosenXPBonus", 
    "getHangarNameMask", 
    "getMaxLevel", 
    "getObjectsLevels", 
    "getResourceCollecting", 
    "getSelectedDiscounts", 
    "getSlotsData", 
    "getTokenCount", 
    "getToyCollection", 
    "getToys", 
    "getVehicleBonusChoices", 
    "isTokenReceived"
  ], 
  "bases": [
    "holiday_ops.requester.HORequester"
  ]
}

### holiday_ops.requester.FriendRequester._FriendRequester__friendHangarState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.requester.FriendRequester"
}

### holiday_ops.requester.FriendRequester.getAtmPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.FriendRequester"
}

### holiday_ops.requester.FriendRequester.getChosenXPBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.FriendRequester"
}

### holiday_ops.requester.FriendRequester.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.FriendRequester"
}

### holiday_ops.requester.FriendRequester.getMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.FriendRequester"
}

### holiday_ops.requester.FriendRequester.getObjectsLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.FriendRequester"
}

### holiday_ops.requester.FriendRequester.getResourceCollecting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.FriendRequester"
}

### holiday_ops.requester.FriendRequester.getSelectedDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.FriendRequester"
}

### holiday_ops.requester.FriendRequester.getSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.FriendRequester"
}

### holiday_ops.requester.FriendRequester.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.FriendRequester"
}

### holiday_ops.requester.FriendRequester.getToyCollection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.FriendRequester"
}

### holiday_ops.requester.FriendRequester.getToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.FriendRequester"
}

### holiday_ops.requester.FriendRequester.getVehicleBonusChoices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.FriendRequester"
}

### holiday_ops.requester.FriendRequester.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.FriendRequester"
}

### holiday_ops.requester.HORequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_itemsCache", 
    "_preprocessValidData", 
    "_requestCache", 
    "dataKey", 
    "getAtmPoints", 
    "getChosenXPBonus", 
    "getHangarNameMask", 
    "getMaxLevel", 
    "getObjectsLevels", 
    "getPiggyBankActiveItemIndex", 
    "getPrevHOLevel", 
    "getResourceCollecting", 
    "getSelectedDiscounts", 
    "getSlotsData", 
    "getTokenCount", 
    "getToyCollection", 
    "getToys", 
    "getVehicleBonusChoices", 
    "isTokenReceived"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
  ]
}

### holiday_ops.requester.HORequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester.getAtmPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester.getChosenXPBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester.getMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester.getObjectsLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester.getPiggyBankActiveItemIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester.getPrevHOLevel

- Kind: method
- Signature: (self, yearName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester.getResourceCollecting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester.getSelectedDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester.getSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester.getToyCollection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester.getToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester.getVehicleBonusChoices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HORequester.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HORequester"
}

### holiday_ops.requester.HolidayOpsToy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_HolidayOpsToy__slotId", 
    "_HolidayOpsToy__slotsCount", 
    "_HolidayOpsToy__totalCount", 
    "_HolidayOpsToy__unseenCount", 
    "_HolidayOpsToy__unseenInCollection", 
    "getCount", 
    "getSlotID", 
    "getUnseenCount", 
    "isNewInCollection"
  ], 
  "bases": [
    "holiday_ops.toy_info.CurrentToyInfo"
  ]
}

### holiday_ops.requester.HolidayOpsToy.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HolidayOpsToy"
}

### holiday_ops.requester.HolidayOpsToy.getSlotID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HolidayOpsToy"
}

### holiday_ops.requester.HolidayOpsToy.getUnseenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HolidayOpsToy"
}

### holiday_ops.requester.HolidayOpsToy.isNewInCollection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.HolidayOpsToy"
}

### holiday_ops.requester.IFriendServiceController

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

### holiday_ops.requester.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IFriendServiceController"
}

### holiday_ops.requester.IItemsCache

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

### holiday_ops.requester.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.requester.IItemsCache"
}

### holiday_ops.requester.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IItemsCache"
}

### holiday_ops.requester.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IItemsCache"
}

### holiday_ops.requester.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.requester.IItemsCache"
}

### holiday_ops.requester.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IItemsCache"
}

### holiday_ops.requester.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.IItemsCache"
}

### holiday_ops.requester.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.requester.IItemsCache"
}

### holiday_ops.requester.INVALID_TOY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops.requester.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### holiday_ops.requester.SyncDataKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "COMPLETED_GUEST_QUESTS", 
    "FRIEND_SLOTS", 
    "HANGAR_NAME_MASK", 
    "INVENTORY_TOYS", 
    "LEVEL", 
    "OBJECTS_LEVELS", 
    "PIGGY_BANK_ACTIVE_ITEM_INDEX", 
    "POINTS", 
    "PREV_HO_LEVEL", 
    "RESOURCE_COLLECTING", 
    "SELECTED_DISCOUNTS", 
    "SLOTS", 
    "STROKE_COUNT", 
    "TOY_COLLECTION", 
    "VEHICLE_BONUS_CHOICES", 
    "XP_BONUS_CHOICE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.requester.YEARS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE", 
    "YEAR27", 
    "getFullYearNumFromYearStr", 
    "getYearNumFromYearStr", 
    "getYearStrFromYearNum"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.requester.YEARS.getFullYearNumFromYearStr

- Kind: method
- Signature: (yearStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.YEARS"
}

### holiday_ops.requester.YEARS.getYearNumFromYearStr

- Kind: method
- Signature: (yearStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.YEARS"
}

### holiday_ops.requester.YEARS.getYearStrFromYearNum

- Kind: method
- Signature: (yearNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.requester.YEARS"
}

### holiday_ops.requester._logger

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

### holiday_ops.requester.viewitems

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

- holiday_ops.requester.AbstractSyncDataRequester — DECLARES_METHOD → holiday_ops.requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- holiday_ops.requester.AbstractSyncDataRequester — DECLARES_METHOD → holiday_ops.requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- holiday_ops.requester.AbstractSyncDataRequester — DECLARES_METHOD → holiday_ops.requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- holiday_ops.requester.AbstractSyncDataRequester — DECLARES_METHOD → holiday_ops.requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- holiday_ops.requester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- holiday_ops.requester.CurrentHOConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.requester.CurrentToyInfo — DECLARES_METHOD → holiday_ops.requester.CurrentToyInfo.getSortPriority (Runtime class dictionary)
- holiday_ops.requester.CurrentToyInfo — DECLARES_METHOD → holiday_ops.requester.CurrentToyInfo.getToyObject (Runtime class dictionary)
- holiday_ops.requester.CurrentToyInfo — INHERITS → holiday_ops.toy_info._BackportToyInfo (Runtime class __bases__)
- holiday_ops.requester.FriendHangarDataKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.requester.FriendRequester — DECLARES_METHOD → holiday_ops.requester.FriendRequester.getAtmPoints (Runtime class dictionary)
- holiday_ops.requester.FriendRequester — DECLARES_METHOD → holiday_ops.requester.FriendRequester.getChosenXPBonus (Runtime class dictionary)
- holiday_ops.requester.FriendRequester — DECLARES_METHOD → holiday_ops.requester.FriendRequester.getHangarNameMask (Runtime class dictionary)
- holiday_ops.requester.FriendRequester — DECLARES_METHOD → holiday_ops.requester.FriendRequester.getMaxLevel (Runtime class dictionary)
- holiday_ops.requester.FriendRequester — DECLARES_METHOD → holiday_ops.requester.FriendRequester.getObjectsLevels (Runtime class dictionary)
- holiday_ops.requester.FriendRequester — DECLARES_METHOD → holiday_ops.requester.FriendRequester.getResourceCollecting (Runtime class dictionary)
- holiday_ops.requester.FriendRequester — DECLARES_METHOD → holiday_ops.requester.FriendRequester.getSelectedDiscounts (Runtime class dictionary)
- holiday_ops.requester.FriendRequester — DECLARES_METHOD → holiday_ops.requester.FriendRequester.getSlotsData (Runtime class dictionary)
- holiday_ops.requester.FriendRequester — DECLARES_METHOD → holiday_ops.requester.FriendRequester.getTokenCount (Runtime class dictionary)
- holiday_ops.requester.FriendRequester — DECLARES_METHOD → holiday_ops.requester.FriendRequester.getToyCollection (Runtime class dictionary)
- holiday_ops.requester.FriendRequester — DECLARES_METHOD → holiday_ops.requester.FriendRequester.getToys (Runtime class dictionary)
- holiday_ops.requester.FriendRequester — DECLARES_METHOD → holiday_ops.requester.FriendRequester.getVehicleBonusChoices (Runtime class dictionary)
- holiday_ops.requester.FriendRequester — DECLARES_METHOD → holiday_ops.requester.FriendRequester.isTokenReceived (Runtime class dictionary)
- holiday_ops.requester.FriendRequester — DECLARES_PROPERTY → holiday_ops.requester.FriendRequester._FriendRequester__friendHangarState (Runtime property descriptor)
- holiday_ops.requester.FriendRequester — INHERITS → holiday_ops.requester.HORequester (Runtime class __bases__)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester._preprocessValidData (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester._requestCache (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester.getAtmPoints (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester.getChosenXPBonus (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester.getHangarNameMask (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester.getMaxLevel (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester.getObjectsLevels (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester.getPiggyBankActiveItemIndex (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester.getPrevHOLevel (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester.getResourceCollecting (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester.getSelectedDiscounts (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester.getSlotsData (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester.getTokenCount (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester.getToyCollection (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester.getToys (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester.getVehicleBonusChoices (Runtime class dictionary)
- holiday_ops.requester.HORequester — DECLARES_METHOD → holiday_ops.requester.HORequester.isTokenReceived (Runtime class dictionary)
- holiday_ops.requester.HORequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- holiday_ops.requester.HolidayOpsToy — DECLARES_METHOD → holiday_ops.requester.HolidayOpsToy.getCount (Runtime class dictionary)
- holiday_ops.requester.HolidayOpsToy — DECLARES_METHOD → holiday_ops.requester.HolidayOpsToy.getSlotID (Runtime class dictionary)
- holiday_ops.requester.HolidayOpsToy — DECLARES_METHOD → holiday_ops.requester.HolidayOpsToy.getUnseenCount (Runtime class dictionary)
- holiday_ops.requester.HolidayOpsToy — DECLARES_METHOD → holiday_ops.requester.HolidayOpsToy.isNewInCollection (Runtime class dictionary)
- holiday_ops.requester.HolidayOpsToy — INHERITS → holiday_ops.toy_info.CurrentToyInfo (Runtime class __bases__)
- holiday_ops.requester.IFriendServiceController — DECLARES_METHOD → holiday_ops.requester.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.requester.IFriendServiceController — DECLARES_METHOD → holiday_ops.requester.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.requester.IFriendServiceController — DECLARES_METHOD → holiday_ops.requester.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.requester.IFriendServiceController — DECLARES_METHOD → holiday_ops.requester.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.requester.IFriendServiceController — DECLARES_METHOD → holiday_ops.requester.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.requester.IFriendServiceController — DECLARES_METHOD → holiday_ops.requester.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.requester.IFriendServiceController — DECLARES_METHOD → holiday_ops.requester.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.requester.IFriendServiceController — DECLARES_METHOD → holiday_ops.requester.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.requester.IFriendServiceController — DECLARES_METHOD → holiday_ops.requester.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.requester.IFriendServiceController — DECLARES_METHOD → holiday_ops.requester.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.requester.IFriendServiceController — DECLARES_METHOD → holiday_ops.requester.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.requester.IFriendServiceController — DECLARES_METHOD → holiday_ops.requester.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.requester.IFriendServiceController — DECLARES_METHOD → holiday_ops.requester.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.requester.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.requester.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.requester.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.requester.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.requester.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.requester.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.requester.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.requester.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.requester.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.requester.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.requester.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.requester.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.requester.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.requester.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.requester.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.requester.IItemsCache — DECLARES_METHOD → holiday_ops.requester.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.requester.IItemsCache — DECLARES_METHOD → holiday_ops.requester.IItemsCache.init (Runtime class dictionary)
- holiday_ops.requester.IItemsCache — DECLARES_METHOD → holiday_ops.requester.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.requester.IItemsCache — DECLARES_METHOD → holiday_ops.requester.IItemsCache.update (Runtime class dictionary)
- holiday_ops.requester.IItemsCache — DECLARES_PROPERTY → holiday_ops.requester.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.requester.IItemsCache — DECLARES_PROPERTY → holiday_ops.requester.IItemsCache.items (Runtime property descriptor)
- holiday_ops.requester.IItemsCache — DECLARES_PROPERTY → holiday_ops.requester.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.requester.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.requester.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- holiday_ops.requester.SyncDataKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.requester.YEARS — DECLARES_METHOD → holiday_ops.requester.YEARS.getFullYearNumFromYearStr (Runtime class dictionary)
- holiday_ops.requester.YEARS — DECLARES_METHOD → holiday_ops.requester.YEARS.getYearNumFromYearStr (Runtime class dictionary)
- holiday_ops.requester.YEARS — DECLARES_METHOD → holiday_ops.requester.YEARS.getYearStrFromYearNum (Runtime class dictionary)
- holiday_ops.requester.YEARS — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.requester — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.requester — IMPORTS → BigWorld (Runtime module namespace reference)
- holiday_ops.requester — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.requester — IMPORTS → logging (Runtime module namespace reference)
- holiday_ops.requester — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:24Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 88 relationships.
