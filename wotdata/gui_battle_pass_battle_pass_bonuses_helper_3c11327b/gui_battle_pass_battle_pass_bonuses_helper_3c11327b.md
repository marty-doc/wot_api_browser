# gui.battle_pass.battle_pass_bonuses_helper runtime API

- Module: gui.battle_pass.battle_pass_bonuses_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:55Z
- Symbols: 150
- Resources: 0

## Runtime symbols

### gui.battle_pass.battle_pass_bonuses_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "BATTLE_PASS_TOKEN_BLUEPRINT_GIFT_OFFER", 
    "BonusesHelper", 
    "BonusesLayoutConsts", 
    "Currency", 
    "DossierBonus", 
    "GUI_ITEM_TYPE", 
    "IOffersDataProvider", 
    "IntelligenceBlueprintBonus", 
    "NationalBlueprintBonus", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "_BaseSubTypeGetter", 
    "_BaseTextGetter", 
    "_BaseValueGetter", 
    "_BlueprintValueGetter", 
    "_CrewBookTextGetter", 
    "_CrewSkinTextGetter", 
    "_CurrenciesSubTypeGetter", 
    "_CurrenciesTextGetter", 
    "_CustomizationSubTypeGetter", 
    "_CustomizationValueGetter", 
    "_DossierTextGetter", 
    "_EquipCoinTextGetter", 
    "_HelperConsts", 
    "_HtmlTextGetter", 
    "_IntCDValueGetter", 
    "_ItemsSubTypeGetter", 
    "_LootboxTextGetter", 
    "_RandomQuestTokenTextGetter", 
    "_RewardSelectSubTypeGetter", 
    "_SUB_TYPE_GETTERS_MAP", 
    "_SelectTokenTextGetter", 
    "_StyleProgressTokenTextGetter", 
    "_StyleProgressTokenValueGetter", 
    "_TEXT_GETTERS_MAP", 
    "_TankmanTokenTextGetter", 
    "_TankmanValueGetter", 
    "_TokenValueGetter", 
    "_VALUE_GETTERS_MAP", 
    "_VehiclesValueGetter", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "getOfferTokenByGift", 
    "getRecruitInfo", 
    "getVehicleCDForIntelligence", 
    "getVehicleCDForNational", 
    "i18n", 
    "icons", 
    "int2roman", 
    "logging", 
    "makeHtmlString", 
    "text_styles", 
    "typing", 
    "viewitems"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper.BATTLE_PASS_TOKEN_BLUEPRINT_GIFT_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BonusesHelper__getSubType", 
    "_BonusesHelper__getValue", 
    "_BonusesHelper__selectGetter", 
    "getParameter", 
    "getTextStrings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper._BonusesHelper__getSubType

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper._BonusesHelper__getValue

- Kind: method
- Signature: (cls, bonus, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper._BonusesHelper__selectGetter

- Kind: method
- Signature: (bonus, getters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "getters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper.getParameter

- Kind: method
- Signature: (cls, bonus, source, parameter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source", 
      "parameter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper.getTextStrings

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.BonusesLayoutConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BIG_ICON_KEY", 
    "BOOL_VALUES", 
    "ID_KEY", 
    "INT_VALUES", 
    "LEVEL_KEY", 
    "MAIN_KEYS", 
    "OVERRIDE_KEY", 
    "PRIORITY_KEY", 
    "RARITY", 
    "VISIBILITY_KEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_DossierBonus__getAchievementImages", 
    "_DossierBonus__getCommonAwardsVOs", 
    "_DossierBonus__getEpicBonusImages", 
    "_DossierBonus__getItems", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getAchievements", 
    "getAchievementsFromDossier", 
    "getBadges", 
    "getRecords"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getAchievementImages

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "block", 
      "record", 
      "iconSize", 
      "withCounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getEpicBonusImages

- Kind: method
- Signature: (self, block, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "block", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getItems

- Kind: method
- Signature: (self, filterFunc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getAchievementsFromDossier

- Kind: method
- Signature: (self, statsBlock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "statsBlock"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.DossierBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider"
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getImageCategory"
  ], 
  "bases": [
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._getFormattedMessage

- Kind: method
- Signature: (self, styleSubset, formattedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleSubset", 
      "formattedValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._getWrapperType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._isFinalFragment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.canPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.formatBlueprintValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.formatUserNameValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintSpecialAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintTooltipName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getImageCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_NationalBlueprintBonus__getNationID", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "_localizedNationName", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getImageCategory", 
    "getLabel", 
    "getLightViewModelData"
  ], 
  "bases": [
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._NationalBlueprintBonus__getNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._getFormattedMessage

- Kind: method
- Signature: (self, styleSubset, formattedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleSubset", 
      "formattedValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._getWrapperType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._isFinalFragment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._localizedNationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.canPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.formatBlueprintValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.formatUserNameValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintSpecialAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintTooltipName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getImageCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.RECRUIT_TMAN_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter.getSubType

- Kind: method
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getItems", 
    "getText"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter.getItems

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter.getText

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BlueprintValueGetter__transformKey", 
    "getValue"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter._BlueprintValueGetter__transformKey

- Kind: method
- Signature: (key, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "key", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getContext", 
    "_getKey", 
    "getItems"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter._getContext

- Kind: method
- Signature: (crewBook)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewBook"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter._getKey

- Kind: method
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter.getItems

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getContext", 
    "_getKey", 
    "getItems"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter._getContext

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter._getKey

- Kind: method
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter.getItems

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._CurrenciesSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._CurrenciesSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CurrenciesSubTypeGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._CurrenciesTextGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._CurrenciesTextGetter.getText

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CurrenciesTextGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._CustomizationSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._CustomizationSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CustomizationSubTypeGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._CustomizationValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._CustomizationValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._CustomizationValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getContext", 
    "_getKey", 
    "getItems"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter._getContext

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter._getKey

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter.getItems

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._EquipCoinTextGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._EquipCoinTextGetter.getText

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._EquipCoinTextGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._HelperConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ACHIVE_KEY", 
    "ACHIVE_TYPE", 
    "BADGE_KEY", 
    "BADGE_TYPE", 
    "CONSUMABLE_TYPE", 
    "CREW_BATTLE_BOOSTER_TYPE", 
    "CREW_BOOK_KEY", 
    "CREW_SKIN_KEY", 
    "DEVICE_BATTLE_BOOSTER_TYPE", 
    "HTML_BONUS_PATH", 
    "LOCKED_STYLE", 
    "MODERNIZED_DEVICE_TYPE", 
    "OPTIONAL_DEVICE_TYPE", 
    "STYLE_3D_TYPE", 
    "TROPHY_DEVICE_TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getContext", 
    "_getKey", 
    "_getPath", 
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter._getContext

- Kind: method
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter._getKey

- Kind: method
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter._getPath

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter.getText

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._IntCDValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._IntCDValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._IntCDValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._ItemsSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._ItemsSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._ItemsSubTypeGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._LootboxTextGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._LootboxTextGetter.getText

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._LootboxTextGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._RandomQuestTokenTextGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._RandomQuestTokenTextGetter.getText

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._RandomQuestTokenTextGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._RewardSelectSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._RewardSelectSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._RewardSelectSubTypeGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_SelectTokenTextGetter__getRealValue", 
    "_SelectTokenTextGetter__offersProvider", 
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter._SelectTokenTextGetter__getRealValue

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter.getText

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenTextGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenTextGetter.getText

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenTextGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._TankmanTokenTextGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._TankmanTokenTextGetter.getText

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._TankmanTokenTextGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._TankmanValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._TankmanValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._TankmanValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._TokenValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._TokenValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._TokenValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._VehiclesValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter"
  ]
}

### gui.battle_pass.battle_pass_bonuses_helper._VehiclesValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.battle_pass_bonuses_helper._VehiclesValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper._logger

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

### gui.battle_pass.battle_pass_bonuses_helper.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.getOfferTokenByGift

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_helpers.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "recruitID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.getVehicleCDForIntelligence

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fragmentCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.getVehicleCDForNational

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fragmentCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_pass.battle_pass_bonuses_helper.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper._BonusesHelper__getSubType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper._BonusesHelper__getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper._BonusesHelper__selectGetter (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper.getParameter (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper.getTextStrings (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.BonusesHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper.BonusesLayoutConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper.Currency — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.Currency.convertExternal (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.Currency — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.Currency.currencyExternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.Currency — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.Currency.currencyInternalName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getAchievementImages (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getEpicBonusImages (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._DossierBonus__getItems (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.DossierBonus._getWrappedBonusList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.format (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.formattedList (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getAchievements (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getAchievementsFromDossier (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getBadges (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.DossierBonus.getRecords (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.DossierBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.fini (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.start (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.stop (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.update (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — DECLARES_PROPERTY → gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.battle_pass.battle_pass_bonuses_helper.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._getDescription (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._getWrapperType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus._isFinalFragment (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.canPacked (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus.getImageCategory (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.IntelligenceBlueprintBonus — INHERITS → gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._NationalBlueprintBonus__getNationID (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._getDescription (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._getWrapperType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._isFinalFragment (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus._localizedNationName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.canPacked (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getImageCategory (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getLabel (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus.getLightViewModelData (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper.NationalBlueprintBonus — INHERITS → gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter.getSubType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter.getItems (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter._BlueprintValueGetter__transformKey (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._BlueprintValueGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter._getContext (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter._getKey (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter.getItems (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CrewBookTextGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter._getContext (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter._getKey (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter.getItems (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CrewSkinTextGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._CurrenciesSubTypeGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._CurrenciesSubTypeGetter.getSubType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CurrenciesSubTypeGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._CurrenciesTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._CurrenciesTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CurrenciesTextGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._CustomizationSubTypeGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._CustomizationSubTypeGetter.getSubType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CustomizationSubTypeGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._CustomizationValueGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._CustomizationValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._CustomizationValueGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter._getContext (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter._getKey (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter.getItems (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._DossierTextGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._EquipCoinTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._EquipCoinTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._EquipCoinTextGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._HelperConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter._getContext (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter._getKey (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter._getPath (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._HtmlTextGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._IntCDValueGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._IntCDValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._IntCDValueGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._ItemsSubTypeGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._ItemsSubTypeGetter.getSubType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._ItemsSubTypeGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._LootboxTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._LootboxTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._LootboxTextGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._RandomQuestTokenTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._RandomQuestTokenTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._RandomQuestTokenTextGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._RewardSelectSubTypeGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._RewardSelectSubTypeGetter.getSubType (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._RewardSelectSubTypeGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseSubTypeGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter._SelectTokenTextGetter__getRealValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._SelectTokenTextGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenTextGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenValueGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._StyleProgressTokenValueGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._TankmanTokenTextGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._TankmanTokenTextGetter.getText (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._TankmanTokenTextGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseTextGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._TankmanValueGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._TankmanValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._TankmanValueGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._TokenValueGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._TokenValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._TokenValueGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper._VehiclesValueGetter — DECLARES_METHOD → gui.battle_pass.battle_pass_bonuses_helper._VehiclesValueGetter.getValue (Runtime class dictionary)
- gui.battle_pass.battle_pass_bonuses_helper._VehiclesValueGetter — INHERITS → gui.battle_pass.battle_pass_bonuses_helper._BaseValueGetter (Runtime class __bases__)
- gui.battle_pass.battle_pass_bonuses_helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_pass.battle_pass_bonuses_helper — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_helper — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_helper — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_helper — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_helper — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_pass.battle_pass_bonuses_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:55Z | runtime_introspection | Read-only REPL inventory: 150 symbols and 146 relationships.
