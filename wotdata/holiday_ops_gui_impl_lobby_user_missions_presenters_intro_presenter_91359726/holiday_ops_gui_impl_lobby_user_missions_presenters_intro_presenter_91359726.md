# holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter runtime API

- Module: holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:14Z
- Symbols: 143
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "HolidayOps", 
    "IHolidayOpsController", 
    "IWinbackController", 
    "IntroPresenter", 
    "ViewComponent", 
    "ViewModel", 
    "absolute_import", 
    "dependency", 
    "getHolidayOpsSetting", 
    "setHolidayOpsSetting", 
    "showHOResourcesIntro"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.HolidayOps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController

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

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_IntroPresenter__hoController", 
    "_IntroPresenter__update", 
    "_IntroPresenter__winbackController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter._IntroPresenter__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.getHolidayOpsSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.setHolidayOpsSetting

- Kind: function
- Signature: (settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.showHOResourcesIntro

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

- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.HolidayOps — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.getQuestIdx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.getQuestType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isModeAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isPromoEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isWinbackQuest (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.parseOfferToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.winbackConfig (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.winbackPromoURL (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.winbackQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter._IntroPresenter__update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addArrayProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addBoolProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addCommand (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addMapProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addNumberProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addRealProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addResourceProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addStringProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addViewModelProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addViewProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getBool (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getMap (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getNumber (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getReal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setBool (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setMap (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setNumber (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setReal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.commit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.hold (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.rollback (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.transaction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:14Z | runtime_introspection | Read-only REPL inventory: 143 symbols and 140 relationships.
