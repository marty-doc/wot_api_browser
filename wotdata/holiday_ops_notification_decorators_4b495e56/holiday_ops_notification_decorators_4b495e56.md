# holiday_ops.notification.decorators runtime API

- Module: holiday_ops.notification.decorators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:23Z
- Symbols: 122
- Resources: 0

## Runtime symbols

### holiday_ops.notification.decorators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "HOFriendResourceCollectingAvailableDecorator", 
    "HOFriendResourceReminderDecorator", 
    "HOMarketplaceAvailableDecorator", 
    "HOMessageButtonDecorator", 
    "HONoFriendsReminderDecorator", 
    "HOResourceReminderDecorator", 
    "HOSackOwnerReminderDecorator", 
    "HolidayOpsGFNotificationTemplates", 
    "IGlobalListener", 
    "IHolidayOpsController", 
    "MessageDecorator", 
    "NOTIFICATION_BUTTON_STATE", 
    "NOTIFICATION_TYPE", 
    "NotificationGroup", 
    "NotificationGuiSettings", 
    "NotificationPriorityLevel", 
    "R", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getCache", 
    "makeTooltip", 
    "uuid"
  ]
}

### holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

### holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator"
}

### holiday_ops.notification.decorators.HOFriendResourceReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOFriendResourceReminderDecorator__makeEntity", 
    "_HOFriendResourceReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

### holiday_ops.notification.decorators.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeEntity

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOFriendResourceReminderDecorator"
}

### holiday_ops.notification.decorators.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOFriendResourceReminderDecorator"
}

### holiday_ops.notification.decorators.HOFriendResourceReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOFriendResourceReminderDecorator"
}

### holiday_ops.notification.decorators.HOFriendResourceReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOFriendResourceReminderDecorator"
}

### holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOMarketplaceAvailableDecorator__makeEntity", 
    "_HOMarketplaceAvailableDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

### holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator"
}

### holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator"
}

### holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator"
}

### holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator"
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HOMessageButtonDecorator__doUpdateButtons", 
    "_HOMessageButtonDecorator__updateButtonsOnQueueChanged", 
    "_getButtonState", 
    "_hoController", 
    "_isButtonEnabled", 
    "_make", 
    "_updateButtons", 
    "_updateEntityButtons", 
    "clear", 
    "onDequeued", 
    "onEnqueued", 
    "onUnitFlagsChanged"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator._HOMessageButtonDecorator__doUpdateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator._HOMessageButtonDecorator__updateButtonsOnQueueChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator._getButtonState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator._isButtonEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator._updateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator._updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

### holiday_ops.notification.decorators.HOMessageButtonDecorator.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

### holiday_ops.notification.decorators.HONoFriendsReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HONoFriendsReminderDecorator__makeEntity", 
    "_HONoFriendsReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

### holiday_ops.notification.decorators.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeEntity

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HONoFriendsReminderDecorator"
}

### holiday_ops.notification.decorators.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HONoFriendsReminderDecorator"
}

### holiday_ops.notification.decorators.HONoFriendsReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HONoFriendsReminderDecorator"
}

### holiday_ops.notification.decorators.HONoFriendsReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HONoFriendsReminderDecorator"
}

### holiday_ops.notification.decorators.HOResourceReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOResourceReminderDecorator__makeEntity", 
    "_HOResourceReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

### holiday_ops.notification.decorators.HOResourceReminderDecorator._HOResourceReminderDecorator__makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOResourceReminderDecorator"
}

### holiday_ops.notification.decorators.HOResourceReminderDecorator._HOResourceReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOResourceReminderDecorator"
}

### holiday_ops.notification.decorators.HOResourceReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOResourceReminderDecorator"
}

### holiday_ops.notification.decorators.HOResourceReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOResourceReminderDecorator"
}

### holiday_ops.notification.decorators.HOSackOwnerReminderDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOSackOwnerReminderDecorator__makeEntity", 
    "_HOSackOwnerReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

### holiday_ops.notification.decorators.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOSackOwnerReminderDecorator"
}

### holiday_ops.notification.decorators.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOSackOwnerReminderDecorator"
}

### holiday_ops.notification.decorators.HOSackOwnerReminderDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOSackOwnerReminderDecorator"
}

### holiday_ops.notification.decorators.HOSackOwnerReminderDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.HOSackOwnerReminderDecorator"
}

### holiday_ops.notification.decorators.HolidayOpsGFNotificationTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "HO_ATTACHED_3D_REWARDS", 
    "HO_CHALLENGE_REWARDS", 
    "HO_MASTERY_REWARDS", 
    "HO_NEW_REWARD_KIT", 
    "HO_PIGGY_BANK_MULTIPLE_REWARDS", 
    "HO_PIGGY_BANK_ONE_REWARD", 
    "HO_QUEST_REWARDS", 
    "HO_RECEIVING_AWARDS", 
    "HO_RESOURCES_REMINDER", 
    "HO_SACKS_RARE_LOOT", 
    "HO_SACK_OWNER_MISSION_COMPLETED", 
    "HO_SACK_OWNER_REMINDER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.notification.decorators.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### holiday_ops.notification.decorators.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IGlobalListener"
}

### holiday_ops.notification.decorators.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IGlobalListener"
}

### holiday_ops.notification.decorators.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IGlobalListener"
}

### holiday_ops.notification.decorators.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IGlobalListener"
}

### holiday_ops.notification.decorators.IHolidayOpsController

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

### holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

### holiday_ops.notification.decorators.MessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_make", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### holiday_ops.notification.decorators.MessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator"
}

### holiday_ops.notification.decorators.MessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator"
}

### holiday_ops.notification.decorators.MessageDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator"
}

### holiday_ops.notification.decorators.MessageDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator"
}

### holiday_ops.notification.decorators.MessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator"
}

### holiday_ops.notification.decorators.MessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator"
}

### holiday_ops.notification.decorators.NOTIFICATION_BUTTON_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "ENABLED", 
    "HIDDEN", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.decorators.NOTIFICATION_TYPE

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

### holiday_ops.notification.decorators.NotificationGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "INFO", 
    "INVITE", 
    "OFFER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.decorators.NotificationGuiSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_NotificationGuiSettings__customEvent", 
    "_NotificationGuiSettings__validate", 
    "auxData", 
    "decorator", 
    "getCustomEvent", 
    "groupID", 
    "isAlert", 
    "isNotify", 
    "lifeTime", 
    "messageSubtype", 
    "messageType", 
    "onlyNCList", 
    "onlyPopUp", 
    "priorityLevel", 
    "setCustomEvent", 
    "showAt"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.NotificationGuiSettings"
}

### holiday_ops.notification.decorators.NotificationGuiSettings.getCustomEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.NotificationGuiSettings"
}

### holiday_ops.notification.decorators.NotificationGuiSettings.setCustomEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.NotificationGuiSettings"
}

### holiday_ops.notification.decorators.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.notification.decorators.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.notification.decorators.NotificationPriorityLevel"
}

### holiday_ops.notification.decorators.getCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.notification.decorators.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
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

- holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOFriendResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.decorators.HOFriendResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.decorators.HOFriendResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOFriendResourceReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.HOFriendResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOFriendResourceReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HOFriendResourceReminderDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator._HOMessageButtonDecorator__doUpdateButtons (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator._HOMessageButtonDecorator__updateButtonsOnQueueChanged (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator._getButtonState (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator._isButtonEnabled (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator._make (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator._updateButtons (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator._updateEntityButtons (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator.clear (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator.onDequeued (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator.onEnqueued (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOMessageButtonDecorator.onUnitFlagsChanged (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.notification.decorators.HOMessageButtonDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HONoFriendsReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.decorators.HONoFriendsReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.decorators.HONoFriendsReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HONoFriendsReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.HONoFriendsReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HONoFriendsReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HONoFriendsReminderDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOResourceReminderDecorator._HOResourceReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.decorators.HOResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOResourceReminderDecorator._HOResourceReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.decorators.HOResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOResourceReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.HOResourceReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOResourceReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HOResourceReminderDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOSackOwnerReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.decorators.HOSackOwnerReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.decorators.HOSackOwnerReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOSackOwnerReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.HOSackOwnerReminderDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.HOSackOwnerReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HOSackOwnerReminderDecorator — INHERITS → holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HolidayOpsGFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener — DECLARES_METHOD → holiday_ops.notification.decorators.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- holiday_ops.notification.decorators.IGlobalListener — DECLARES_METHOD → holiday_ops.notification.decorators.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- holiday_ops.notification.decorators.IGlobalListener — DECLARES_METHOD → holiday_ops.notification.decorators.IGlobalListener.startGlobalListening (Runtime class dictionary)
- holiday_ops.notification.decorators.IGlobalListener — DECLARES_METHOD → holiday_ops.notification.decorators.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- holiday_ops.notification.decorators.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_METHOD → holiday_ops.notification.decorators.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.decorators.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.decorators.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.decorators.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.decorators.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.decorators.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.decorators.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.notification.decorators.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.notification.decorators.MessageDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.MessageDecorator._make (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator — DECLARES_METHOD → holiday_ops.notification.decorators.MessageDecorator.update (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.NOTIFICATION_BUTTON_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.decorators.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.decorators.NotificationGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.decorators.NotificationGuiSettings — DECLARES_METHOD → holiday_ops.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate (Runtime class dictionary)
- holiday_ops.notification.decorators.NotificationGuiSettings — DECLARES_METHOD → holiday_ops.notification.decorators.NotificationGuiSettings.getCustomEvent (Runtime class dictionary)
- holiday_ops.notification.decorators.NotificationGuiSettings — DECLARES_METHOD → holiday_ops.notification.decorators.NotificationGuiSettings.setCustomEvent (Runtime class dictionary)
- holiday_ops.notification.decorators.NotificationGuiSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.decorators.NotificationPriorityLevel — DECLARES_METHOD → holiday_ops.notification.decorators.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.notification.decorators.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.decorators — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.notification.decorators — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.notification.decorators — IMPORTS → uuid (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:23Z | runtime_introspection | Read-only REPL inventory: 122 symbols and 127 relationships.
