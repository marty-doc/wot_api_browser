# fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter runtime API

- Module: fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:57Z
- Symbols: 292
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FunRandomVehiclesInfoPresenter", 
    "Vehicle", 
    "VehiclesInfoPresenter", 
    "absolute_import"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.FunRandomVehiclesInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_toModelItem"
  ], 
  "bases": [
    "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.FunRandomVehiclesInfoPresenter._toModelItem

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.FunRandomVehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_vehicles_info_presenter.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehiclesInfoPresenter__customizationService", 
    "_VehiclesInfoPresenter__fillVehicles", 
    "_VehiclesInfoPresenter__onUpdateVehicles", 
    "_VehiclesInfoPresenter__rentalsCtrl", 
    "_VehiclesInfoPresenter__setItem", 
    "_VehiclesInfoPresenter__setupVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._toModelItem

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.FunRandomVehiclesInfoPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.FunRandomVehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.FunRandomVehiclesInfoPresenter — INHERITS → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.VehiclesInfoPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__createModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._buildCrew (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._calcSellPrice (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._compare (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._getDescriptor (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._getShortInfo (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._mayPurchase (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._parseCompDescr (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._parserOptDevs (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._sortByType (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.calcCrewBonuses (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.checkUndamagedState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.clearCustomState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.clearPostProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.copyCrew (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.createAppliedOutfits (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAnchors (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getBonusCamo (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewWithSkills (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getCustomState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getDisclaimerTag (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getExtraIconInfo (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getGUIEmblemID (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getMechanics (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getNewC11nItems (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getOutfit (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getOutfitComponent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getPerfectCrew (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getRentPackage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getShopIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getSimilarCrew (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getUnlocksDescr (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasBonusCamo (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasDisclaimer (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasLimitedRestore (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasLockMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasOutfit (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasStyle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.initCrew (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.installPostProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.installPostProgressionItem (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoEquipFull (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoLoadFull (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCustomStateSet (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isGroupReady (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPreviewAllowed (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRecentlyRestored (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRestoreAvailable (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRestorePossible (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRoleSlotExists (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRotationApplied (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayPurchase (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayRent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayRestore (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.postProgressionAvailability (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setCustomOutfit (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setCustomState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setOutfits (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.activeInNationGroup (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.ammoMaxSize (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.ammoMinSize (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.battleAbilities (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.battleBoosters (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.bonuses (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.buyPrices (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canNotBeSold (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canSell (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canTradeIn (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.canTradeOff (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.chassis (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.clanLock (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.compactDescr (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.consumables (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.crew (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.crewIndices (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.currentSeasonRent (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.dailyXPFactor (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.discountPercentage (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.engine (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.fuelTank (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.fullDescription (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.groupIDs (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.gun (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasBattleTurrets (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasConsumables (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasCrew (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasModulesToSelect (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasNationGroup (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasOptionalDevices (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasRentPackages (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasShells (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.hasTurrets (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.health (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.icon (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconContour (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconSmall (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconUnique (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.iconUniqueLight (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.invID (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAlive (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoEmpty (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoFull (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoEquip (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoLoad (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoRentStyle (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoRepair (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAutoReturn (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isAwaitingBattle (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isBroken (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCollectible (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewFull (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewHidden (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isCrewLocked (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabled (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabledForBuy (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEarnCrystals (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isElite (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEquipmentLocked (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isEvent (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isExternalRent (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFavorite (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFreeExchange (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFreeXpReserve (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isFullyElite (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInBattle (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInPrebattle (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInUnit (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isLocked (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isModeHidden (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isObserver (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isOutfitLocked (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPostProgressionActive (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPostProgressionExists (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPremium (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPremiumIGR (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isPurchased (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isReadyToFight (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRentAvailable (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRentPromotion (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRentable (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRented (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRoleSlotActive (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isScout (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSeasonRent (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSecret (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSelected (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isSpecial (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isStorageHidden (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTelecom (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTelecomDealOver (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTelecomRent (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTradeInAvailable (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isUnique (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isUnrecoverable (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isWheeledTech (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isWotPlus (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.isXPToTman (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.lastCrew (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.level (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.lock (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.longUserName (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.maxRentDuration (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.minRentDuration (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.minRentPrice (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.miscAttrs (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.modelState (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.modules (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.name (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.optDevices (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.outfits (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.postProgression (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.radio (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentCompensation (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentExpiryState (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentExpiryTime (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentLeftBattles (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentLeftTime (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentLeftWins (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentPackages (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentalIsActive (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rentalIsOver (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.repairCost (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.restorePrice (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.role (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.roleActions (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.roleActionsLabels (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.roleLabel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rotationGroupIdx (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.rotationGroupNum (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.searchableShortUserName (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.searchableUserName (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.settings (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.setupLayouts (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.shells (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.shortUserName (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tags (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tradeOffPrice (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.turret (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.type (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeBigIconResource (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeDescr (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeOfLockingArena (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.typeUserName (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.unlockedBy (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.userName (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle.xp (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_vehicles_info_presenter.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:57Z | runtime_introspection | Read-only REPL inventory: 292 symbols and 291 relationships.
