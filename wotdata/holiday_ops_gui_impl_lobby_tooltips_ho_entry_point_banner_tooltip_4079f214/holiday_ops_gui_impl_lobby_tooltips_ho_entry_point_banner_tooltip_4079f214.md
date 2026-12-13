# holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip runtime API

- Module: holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:10Z
- Symbols: 157
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "HOEntryPointBannerTooltip", 
    "HoEntryPointBannerTooltipModel", 
    "HolidayOpsAtmospherePresenter", 
    "IHolidayOpsController", 
    "IS_ROMAN_NUMBERS_ALLOWED", 
    "R", 
    "ViewImpl", 
    "ViewModel", 
    "ViewSettings", 
    "absolute_import", 
    "copy", 
    "dependency", 
    "getHOBonusPacker", 
    "getHOGeneralConfig", 
    "getHOLevelUpBonusSortOrder", 
    "packBonusModelAndTooltipData", 
    "splitBonuses", 
    "time_utils", 
    "typing"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_HOEntryPointBannerTooltip__hoController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillRewards", 
    "_onLoading", 
    "_pickState", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip._fillRewards

- Kind: method
- Signature: (self, tx, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip._pickState

- Kind: method
- Signature: (self, level, currentPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "STATE_INTRO", 
    "STATE_IN_PROGRESS", 
    "STATE_MAXED", 
    "_initialize", 
    "getCurrentPoints", 
    "getIsRomanNumbersAllowed", 
    "getLevel", 
    "getMaxPoints", 
    "getProgressionState", 
    "getRewardsType", 
    "getTimeLeft", 
    "rewards", 
    "setCurrentPoints", 
    "setIsRomanNumbersAllowed", 
    "setLevel", 
    "setMaxPoints", 
    "setProgressionState", 
    "setTimeLeft"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.getIsRomanNumbersAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.getMaxPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.setCurrentPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.setIsRomanNumbersAllowed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.setMaxPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.setProgressionState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.setTimeLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HolidayOpsAtmospherePresenter__hoController", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereMaxLevelLimit", 
    "getLevel", 
    "getLevelProgress", 
    "getMaxLevel", 
    "getNextLevel", 
    "getPointsLimitByLevel", 
    "getReachedLevel", 
    "getTotalAtmospherePoints", 
    "isMaxLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getLevelProgress

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getMaxLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getNextLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getPointsLimitByLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getReachedLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.isMaxLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController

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

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IS_ROMAN_NUMBERS_ALLOWED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel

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

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.getHOBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.getHOGeneralConfig

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.getHOLevelUpBonusSortOrder

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.splitBonuses

- Kind: function
- Signature: (bonuses)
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

- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip._fillRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip._pickState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HOEntryPointBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.getCurrentPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.getIsRomanNumbersAllowed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.getMaxPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.getProgressionState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.getRewardsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.getTimeLeft (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.setCurrentPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.setIsRomanNumbersAllowed (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.setLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.setMaxPoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.setProgressionState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.setTimeLeft (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel.rewards (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HoEntryPointBannerTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getLevelProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getNextLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getPointsLimitByLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getReachedLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter.isMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.HolidayOpsAtmospherePresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addArrayProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addBoolProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addCommand (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addMapProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addNumberProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addRealProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addResourceProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addStringProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addViewModelProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._addViewProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getBool (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getMap (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getNumber (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getReal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._getViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setBool (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setMap (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setNumber (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setReal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel._setViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel.commit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel.hold (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel.rollback (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel.transaction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip — IMPORTS → copy (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.tooltips.ho_entry_point_banner_tooltip — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:10Z | runtime_introspection | Read-only REPL inventory: 157 symbols and 156 relationships.
