# gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view runtime API

- Module: gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:01:06Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BoosterCategory", 
    "IBoostersController", 
    "IGoodiesCache", 
    "IWebController", 
    "PersonalReservesTooltipView", 
    "R", 
    "ReservesEntryPointModel", 
    "ViewImpl", 
    "ViewSettings", 
    "addDisabledCategories", 
    "addToReserveArrayByCategory", 
    "dependency", 
    "getActiveBoosters", 
    "getTotalLimitedReserves", 
    "getTotalReadyReserves", 
    "typing"
  ]
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.BoosterCategory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CLAN", 
    "EVENT", 
    "PERSONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getExpirableBoosters", 
    "isGameModeSupported", 
    "onBoostersDataUpdate", 
    "onClanReserveTick", 
    "onGameModeStatusChange", 
    "onPersonalReserveTick", 
    "selectRandomBattle", 
    "setCardHintSeenFor", 
    "shouldShowOnBoardingCardHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.getExpirableBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.isGameModeSupported

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.setCardHintSeenFor

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.shouldShowOnBoardingCardHint

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_boosters", 
    "_canAddEmptySection", 
    "_getEvents", 
    "_goodiesCache", 
    "_isInClan", 
    "_onLoading", 
    "_update", 
    "_webCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._canAddEmptySection

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._isInClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getDisabledCategories", 
    "getDisabledCategoriesType", 
    "getExpiringReserveWillExpireSoon", 
    "getIsClanMember", 
    "getReserves", 
    "getReservesType", 
    "getTotalLimitedReserves", 
    "getTotalReserves", 
    "openBoosterNavigation", 
    "setDisabledCategories", 
    "setExpiringReserveWillExpireSoon", 
    "setIsClanMember", 
    "setReserves", 
    "setTotalLimitedReserves", 
    "setTotalReserves"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getDisabledCategories

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getDisabledCategoriesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getExpiringReserveWillExpireSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getIsClanMember

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getReservesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getTotalLimitedReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getTotalReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setDisabledCategories

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setExpiringReserveWillExpireSoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setIsClanMember

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setReserves

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setTotalLimitedReserves

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setTotalReserves

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl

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

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings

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

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings"
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.addDisabledCategories

- Kind: function
- Signature: (modelArray, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.addToReserveArrayByCategory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.getActiveBoosters

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.getTotalLimitedReserves

- Kind: function
- Signature: (cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.getTotalReadyReserves

- Kind: function
- Signature: (cache)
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

- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.BoosterCategory — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.getExpirableBoosters (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.isGameModeSupported (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.selectRandomBattle (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.setCardHintSeenFor (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController.shouldShowOnBoardingCardHint (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IBoostersController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._canAddEmptySection (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._getEvents (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._isInClan (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView._update (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.PersonalReservesTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getDisabledCategories (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getDisabledCategoriesType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getExpiringReserveWillExpireSoon (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getIsClanMember (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getReservesType (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getTotalLimitedReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.getTotalReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setDisabledCategories (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setExpiringReserveWillExpireSoon (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setIsClanMember (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setTotalLimitedReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel.setTotalReserves (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ReservesEntryPointModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves.tooltips.personal_reserves_tooltip_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:01:06Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 99 relationships.
