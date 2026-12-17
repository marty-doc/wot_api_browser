# HolidayOpsPersonality runtime API

- Module: HolidayOpsPersonality
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:18Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### HolidayOpsPersonality

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "CELEBRITY_QUEST_GROUP", 
    "CelebrityQuestBuilder", 
    "CurrentHOConstants", 
    "PetPromoInfoPresenter", 
    "R", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "VignettePresenter", 
    "YEARS_INFO", 
    "_logger", 
    "absolute_import", 
    "addBattleProgressCategory", 
    "addBonusMerger", 
    "addBonusReaders", 
    "fini", 
    "g_systemEvents", 
    "gui_ho_constants", 
    "ho_constants", 
    "init", 
    "initScaleformGuiTypes", 
    "isCelebrityQuest", 
    "logging", 
    "mergeToys", 
    "partial", 
    "preInit", 
    "readBonusHOToy", 
    "registerC11nMessageLockAliases", 
    "registerDynamicPetPromoInfoPresenters", 
    "registerDynamicRandomHangarPresenters", 
    "registerFinancialPackers", 
    "registerHOBonusPackers", 
    "registerHOFormatters", 
    "registerHOLobby", 
    "registerHONotifications", 
    "registerHOReplayRecordMap", 
    "registerHoPbsProgressionPresenter", 
    "registerHolidayBanner", 
    "registerHolidayOpsAwardControllers", 
    "registerHolidayOpsBattleRepo", 
    "registerHolidayOpsBonuses", 
    "registerHolidayOpsControllers", 
    "registerHolidayOpsSMTypes", 
    "registerHolidayOpsScaleform", 
    "registerHolidayOpsTextFormatters", 
    "registerHolidayOpsTypes", 
    "registerHolidayOpsUtilWebAPI", 
    "registerLootBoxInfoPage", 
    "registerLootBoxMainView", 
    "registerQuestBuilder", 
    "registerShopBuyGold", 
    "registerSpecialQuestsCheckers", 
    "registerUmgPresenters", 
    "start"
  ]
}

### HolidayOpsPersonality.CELEBRITY_QUEST_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### HolidayOpsPersonality.CelebrityQuestBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.IQuestBuilder"
  ]
}

### HolidayOpsPersonality.CelebrityQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.CelebrityQuestBuilder", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "questType", 
      "qID", 
      "data", 
      "progress", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/event_items.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.CelebrityQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.CelebrityQuestBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "questType", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/event_items.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.CurrentHOConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### HolidayOpsPersonality.PetPromoInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PetPromoInfoPresenter__fillModel", 
    "_PetPromoInfoPresenter__hoController", 
    "_PetPromoInfoPresenter__isEqualIDs", 
    "_PetPromoInfoPresenter__onChallengeSelect", 
    "_PetPromoInfoPresenter__onPurchase", 
    "_PetPromoInfoPresenter__petController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "getPathToPlugin", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/pet_promo_info_presenter.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__isEqualIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/pet_promo_info_presenter.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__onChallengeSelect

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/pet_promo_info_presenter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__onPurchase

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/pet_promo_info_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.PetPromoInfoPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/pet_promo_info_presenter.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.PetPromoInfoPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/pet_promo_info_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### HolidayOpsPersonality.PetPromoInfoPresenter.getPathToPlugin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/pet_promo_info_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.PetPromoInfoPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
}

### HolidayOpsPersonality.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HOLIDAY_OPS", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### HolidayOpsPersonality.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### HolidayOpsPersonality.VignettePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_VignettePresenter__fillModel", 
    "_VignettePresenter__hoController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoaded", 
    "_onLoading", 
    "getPathToPlugin", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### HolidayOpsPersonality.VignettePresenter._VignettePresenter__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.VignettePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/vignette_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.VignettePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.VignettePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/vignette_presenter.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.VignettePresenter._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.VignettePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/vignette_presenter.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### HolidayOpsPersonality.VignettePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.VignettePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/vignette_presenter.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### HolidayOpsPersonality.VignettePresenter.getPathToPlugin

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.VignettePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/vignette_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.VignettePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HolidayOpsPersonality.VignettePresenter"
}

### HolidayOpsPersonality.YEARS_INFO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CURRENT_YEAR", 
    "CURRENT_YEAR_STR", 
    "FIRST_YEAR", 
    "YearType", 
    "_COLLECTION_KEY_BY_YEAR", 
    "_TOY_COLLECTION_BYTES_BY_YEAR", 
    "_TOY_COLLECTION_OFFSETS", 
    "_checkCorrectYearNum", 
    "_initToyCollectionOffsets", 
    "allYearsDecreasingIter", 
    "archiveYearsDecreasingIter", 
    "convertYearToNum", 
    "getCollectionKeyForYear", 
    "getToyCollectionBytesForYear", 
    "getToyCollectionMaxToyID", 
    "getToyCollectionOffsetForYear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### HolidayOpsPersonality.YEARS_INFO._checkCorrectYearNum

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.YEARS_INFO._initToyCollectionOffsets

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.YEARS_INFO.allYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.YEARS_INFO.archiveYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.YEARS_INFO.convertYearToNum

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.YEARS_INFO.getCollectionKeyForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.YEARS_INFO.getToyCollectionBytesForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.YEARS_INFO.getToyCollectionMaxToyID

- Kind: method
- Signature: (cls, year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.YEARS_INFO.getToyCollectionOffsetForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "year"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality._logger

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

### HolidayOpsPersonality.addBattleProgressCategory

- Kind: function
- Signature: (extBattleProgressCategory, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extBattleProgressCategory", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.addBonusMerger

- Kind: function
- Signature: (bonusMergers, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusMergers", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.addBonusReaders

- Kind: function
- Signature: (bonusReaders, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusReaders", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/HolidayOpsPersonality.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.g_systemEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "onDependencyConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onFestivityConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDependenciesReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBeforeSend", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "system_events.SystemEvents"
}

### HolidayOpsPersonality.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/HolidayOpsPersonality.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.initScaleformGuiTypes

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiConstants", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.isCelebrityQuest

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/server_events/event_helpers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.mergeToys

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "total", 
      "key", 
      "value", 
      "isLeaf", 
      "count"
    ], 
    "code_flags": 16455, 
    "defaults": [
      "False", 
      "1"
    ], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/optional_bonuses.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### HolidayOpsPersonality.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### HolidayOpsPersonality.preInit

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/HolidayOpsPersonality.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.readBonusHOToy

- Kind: function
- Signature: (bonus, name, section, eventType, year, checkLimit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "bonus", 
      "name", 
      "section", 
      "eventType", 
      "year", 
      "checkLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/bonus_reader.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerC11nMessageLockAliases

- Kind: function
- Signature: (alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "alias"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerDynamicPetPromoInfoPresenters

- Kind: function
- Signature: (accessor, presenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "accessor", 
      "presenter"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerDynamicRandomHangarPresenters

- Kind: function
- Signature: (accessor, presenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "accessor", 
      "presenter"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerFinancialPackers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/battle_results/economics/financial_report_packers.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHOBonusPackers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/__init__.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHOFormatters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/messenger/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHOLobby

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/__init__.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHONotifications

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/notification/__init__.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHOReplayRecordMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/battle_results/records.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHoPbsProgressionPresenter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/battle_results/missions_progress/ho_pbs_challenge_progress.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHolidayBanner

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/__init__.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHolidayOpsAwardControllers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/__init__.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHolidayOpsBattleRepo

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/battle_control/controllers/repository.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHolidayOpsBonuses

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/__init__.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHolidayOpsControllers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/__init__.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHolidayOpsSMTypes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/__init__.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHolidayOpsScaleform

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/Scaleform/__init__.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHolidayOpsTextFormatters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/__init__.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHolidayOpsTypes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/__init__.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerHolidayOpsUtilWebAPI

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/__init__.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerLootBoxInfoPage

- Kind: function
- Signature: (validator, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "validator", 
      "alias"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerLootBoxMainView

- Kind: function
- Signature: (validator, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "validator", 
      "alias"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerQuestBuilder

- Kind: function
- Signature: (questBuilder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questBuilder"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerShopBuyGold

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/shop.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerSpecialQuestsCheckers

- Kind: function
- Signature: (name, checker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "checker"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.registerUmgPresenters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/__init__.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HolidayOpsPersonality.start

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/HolidayOpsPersonality.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- HolidayOpsPersonality.CelebrityQuestBuilder — DECLARES_METHOD → HolidayOpsPersonality.CelebrityQuestBuilder.buildQuest (Runtime class dictionary)
- HolidayOpsPersonality.CelebrityQuestBuilder — DECLARES_METHOD → HolidayOpsPersonality.CelebrityQuestBuilder.isSuitableQuest (Runtime class dictionary)
- HolidayOpsPersonality.CelebrityQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- HolidayOpsPersonality.CurrentHOConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- HolidayOpsPersonality.PetPromoInfoPresenter — DECLARES_METHOD → HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__fillModel (Runtime class dictionary)
- HolidayOpsPersonality.PetPromoInfoPresenter — DECLARES_METHOD → HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__isEqualIDs (Runtime class dictionary)
- HolidayOpsPersonality.PetPromoInfoPresenter — DECLARES_METHOD → HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__onChallengeSelect (Runtime class dictionary)
- HolidayOpsPersonality.PetPromoInfoPresenter — DECLARES_METHOD → HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__onPurchase (Runtime class dictionary)
- HolidayOpsPersonality.PetPromoInfoPresenter — DECLARES_METHOD → HolidayOpsPersonality.PetPromoInfoPresenter._getEvents (Runtime class dictionary)
- HolidayOpsPersonality.PetPromoInfoPresenter — DECLARES_METHOD → HolidayOpsPersonality.PetPromoInfoPresenter._onLoading (Runtime class dictionary)
- HolidayOpsPersonality.PetPromoInfoPresenter — DECLARES_METHOD → HolidayOpsPersonality.PetPromoInfoPresenter.getPathToPlugin (Runtime class dictionary)
- HolidayOpsPersonality.PetPromoInfoPresenter — DECLARES_PROPERTY → HolidayOpsPersonality.PetPromoInfoPresenter.viewModel (Runtime property descriptor)
- HolidayOpsPersonality.PetPromoInfoPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- HolidayOpsPersonality.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- HolidayOpsPersonality.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- HolidayOpsPersonality.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- HolidayOpsPersonality.VignettePresenter — DECLARES_METHOD → HolidayOpsPersonality.VignettePresenter._VignettePresenter__fillModel (Runtime class dictionary)
- HolidayOpsPersonality.VignettePresenter — DECLARES_METHOD → HolidayOpsPersonality.VignettePresenter._getEvents (Runtime class dictionary)
- HolidayOpsPersonality.VignettePresenter — DECLARES_METHOD → HolidayOpsPersonality.VignettePresenter._onLoaded (Runtime class dictionary)
- HolidayOpsPersonality.VignettePresenter — DECLARES_METHOD → HolidayOpsPersonality.VignettePresenter._onLoading (Runtime class dictionary)
- HolidayOpsPersonality.VignettePresenter — DECLARES_METHOD → HolidayOpsPersonality.VignettePresenter.getPathToPlugin (Runtime class dictionary)
- HolidayOpsPersonality.VignettePresenter — DECLARES_PROPERTY → HolidayOpsPersonality.VignettePresenter.viewModel (Runtime property descriptor)
- HolidayOpsPersonality.VignettePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- HolidayOpsPersonality.YEARS_INFO — DECLARES_METHOD → HolidayOpsPersonality.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO — DECLARES_METHOD → HolidayOpsPersonality.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO — DECLARES_METHOD → HolidayOpsPersonality.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO — DECLARES_METHOD → HolidayOpsPersonality.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO — DECLARES_METHOD → HolidayOpsPersonality.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO — DECLARES_METHOD → HolidayOpsPersonality.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO — DECLARES_METHOD → HolidayOpsPersonality.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO — DECLARES_METHOD → HolidayOpsPersonality.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO — DECLARES_METHOD → HolidayOpsPersonality.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- HolidayOpsPersonality.YEARS_INFO — INHERITS → __builtin__.object (Runtime class __bases__)
- HolidayOpsPersonality.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- HolidayOpsPersonality — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- HolidayOpsPersonality — EXPOSES_RUNTIME_INSTANCE → system_events.SystemEvents (Instance found in module global namespace)
- HolidayOpsPersonality — IMPORTS → holiday_ops.gui.ho_constants (Runtime module namespace reference)
- HolidayOpsPersonality — IMPORTS → holiday_ops_common.ho_constants (Runtime module namespace reference)
- HolidayOpsPersonality — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:18Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 39 relationships.
