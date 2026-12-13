# gui.impl.lobby.page.reserves_entry_point_presenter runtime API

- Module: gui.impl.lobby.page.reserves_entry_point_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:00:52Z
- Symbols: 150
- Resources: 0

## Runtime symbols

### gui.impl.lobby.page.reserves_entry_point_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BoosterCategory", 
    "BoosterModel", 
    "IBoostersController", 
    "IGoodiesCache", 
    "IWebController", 
    "PersonalReservesTooltipView", 
    "R", 
    "ReservesEntryPointModel", 
    "ReservesEntryPointPresenter", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "addDisabledCategories", 
    "addToReserveArrayByCategory", 
    "dependency", 
    "getActiveBoosters", 
    "getNearestExpiryTimeForToday", 
    "getTotalLimitedReserves", 
    "getTotalReadyReserves", 
    "logging", 
    "showBoostersActivation", 
    "time_utils", 
    "typing"
  ]
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterCategory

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

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "_initialize", 
    "getBoosterID", 
    "getIconId", 
    "getInDepot", 
    "getInDepotExpirableAmount", 
    "getInactivationTime", 
    "getIsExpiringSoon", 
    "getIsNew", 
    "getIsPremium", 
    "getMaxBonus", 
    "getMinBonus", 
    "getNextExpirationAmount", 
    "getNextExpirationTime", 
    "getPriceType", 
    "getReserveKind", 
    "getReserveType", 
    "getState", 
    "getTotalDuration", 
    "getWillExpireAfter", 
    "price", 
    "setBoosterID", 
    "setIconId", 
    "setInDepot", 
    "setInDepotExpirableAmount", 
    "setInactivationTime", 
    "setIsExpiringSoon", 
    "setIsNew", 
    "setIsPremium", 
    "setMaxBonus", 
    "setMinBonus", 
    "setNextExpirationAmount", 
    "setNextExpirationTime", 
    "setReserveKind", 
    "setReserveType", 
    "setState", 
    "setTotalDuration", 
    "setWillExpireAfter"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getBoosterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIconId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getInDepot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getInDepotExpirableAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getInactivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIsExpiringSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getMaxBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getMinBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getNextExpirationAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getNextExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getReserveKind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getReserveType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getTotalDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getWillExpireAfter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setBoosterID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIconId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setInDepot

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setInDepotExpirableAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setInactivationTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIsExpiringSoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIsPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setMaxBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setMinBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setNextExpirationAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setNextExpirationTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setReserveKind

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setReserveType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setTotalDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setWillExpireAfter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController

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

### gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.getExpirableBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.isGameModeSupported

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.setCardHintSeenFor

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.shouldShowOnBoardingCardHint

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache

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

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController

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

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.IWebController"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView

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

### gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._canAddEmptySection

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._isInClan

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel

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

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getDisabledCategories

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getDisabledCategoriesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getExpiringReserveWillExpireSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getIsClanMember

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getReservesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getTotalLimitedReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getTotalReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setDisabledCategories

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setExpiringReserveWillExpireSoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setIsClanMember

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setReserves

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setTotalLimitedReserves

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setTotalReserves

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ReservesEntryPointPresenter__boosters", 
    "_ReservesEntryPointPresenter__goodiesCache", 
    "_ReservesEntryPointPresenter__openBoosterNavigation", 
    "_ReservesEntryPointPresenter__updateClanReserves", 
    "_ReservesEntryPointPresenter__updateModel", 
    "_ReservesEntryPointPresenter__webCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._ReservesEntryPointPresenter__openBoosterNavigation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent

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

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent"
}

### gui.impl.lobby.page.reserves_entry_point_presenter._logger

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

### gui.impl.lobby.page.reserves_entry_point_presenter.addDisabledCategories

- Kind: function
- Signature: (modelArray, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.page.reserves_entry_point_presenter.addToReserveArrayByCategory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.page.reserves_entry_point_presenter.getActiveBoosters

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.page.reserves_entry_point_presenter.getNearestExpiryTimeForToday

- Kind: function
- Signature: (cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.page.reserves_entry_point_presenter.getTotalLimitedReserves

- Kind: function
- Signature: (cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.page.reserves_entry_point_presenter.getTotalReadyReserves

- Kind: function
- Signature: (cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.page.reserves_entry_point_presenter.showBoostersActivation

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterCategory — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getBoosterID (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIconId (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getInDepot (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getInDepotExpirableAmount (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getInactivationTime (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIsExpiringSoon (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIsNew (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getIsPremium (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getMaxBonus (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getMinBonus (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getNextExpirationAmount (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getNextExpirationTime (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getReserveKind (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getReserveType (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getState (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getTotalDuration (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.getWillExpireAfter (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setBoosterID (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIconId (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setInDepot (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setInDepotExpirableAmount (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setInactivationTime (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIsExpiringSoon (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIsNew (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setIsPremium (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setMaxBonus (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setMinBonus (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setNextExpirationAmount (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setNextExpirationTime (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setReserveKind (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setReserveType (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setState (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setTotalDuration (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.setWillExpireAfter (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — DECLARES_PROPERTY → gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel.price (Runtime property descriptor)
- gui.impl.lobby.page.reserves_entry_point_presenter.BoosterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.getExpirableBoosters (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.isGameModeSupported (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.selectRandomBattle (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.setCardHintSeenFor (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController.shouldShowOnBoardingCardHint (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IBoostersController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.addListener (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.changeState (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.fini (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getAccountProfile (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getClanCommonData (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getClanDbID (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getClanDossier (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getLimits (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getStateID (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.getWebRequester (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.init (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.invalidate (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isLoggedOn (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.login (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.onStateUpdated (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.removeListener (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.requestUsers (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.resyncLogin (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.sendRequest (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.start (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.stop (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — DECLARES_PROPERTY → gui.impl.lobby.page.reserves_entry_point_presenter.IWebController.isStarted (Runtime property descriptor)
- gui.impl.lobby.page.reserves_entry_point_presenter.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._canAddEmptySection (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._isInClan (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView._update (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView — DECLARES_PROPERTY → gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.reserves_entry_point_presenter.PersonalReservesTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getDisabledCategories (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getDisabledCategoriesType (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getExpiringReserveWillExpireSoon (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getIsClanMember (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getReserves (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getReservesType (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getTotalLimitedReserves (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.getTotalReserves (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setDisabledCategories (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setExpiringReserveWillExpireSoon (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setIsClanMember (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setReserves (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setTotalLimitedReserves (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel.setTotalReserves (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._ReservesEntryPointPresenter__openBoosterNavigation (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateClanReserves (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._ReservesEntryPointPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter — DECLARES_PROPERTY → gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.reserves_entry_point_presenter.ReservesEntryPointPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.reserves_entry_point_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.reserves_entry_point_presenter — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.page.reserves_entry_point_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.page.reserves_entry_point_presenter — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.page.reserves_entry_point_presenter — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.page.reserves_entry_point_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:52Z | runtime_introspection | Read-only REPL inventory: 150 symbols and 146 relationships.
