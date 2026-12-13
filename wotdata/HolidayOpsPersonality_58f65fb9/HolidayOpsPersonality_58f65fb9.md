# HolidayOpsPersonality runtime API

- Module: HolidayOpsPersonality
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:33Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### HolidayOpsPersonality

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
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
  "attribute_count": 4, 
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
  "owner_class": "HolidayOpsPersonality.CelebrityQuestBuilder"
}

### HolidayOpsPersonality.CelebrityQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.CelebrityQuestBuilder"
}

### HolidayOpsPersonality.CurrentHOConstants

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

### HolidayOpsPersonality.PetPromoInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
}

### HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__isEqualIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
}

### HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__onChallengeSelect

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
}

### HolidayOpsPersonality.PetPromoInfoPresenter._PetPromoInfoPresenter__onPurchase

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
}

### HolidayOpsPersonality.PetPromoInfoPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
}

### HolidayOpsPersonality.PetPromoInfoPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
}

### HolidayOpsPersonality.PetPromoInfoPresenter.getPathToPlugin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.PetPromoInfoPresenter"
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
  "attribute_count": 7, 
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
  "attribute_count": 7, 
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
  "attribute_count": 15, 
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
  "owner_class": "HolidayOpsPersonality.VignettePresenter"
}

### HolidayOpsPersonality.VignettePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.VignettePresenter"
}

### HolidayOpsPersonality.VignettePresenter._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.VignettePresenter"
}

### HolidayOpsPersonality.VignettePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.VignettePresenter"
}

### HolidayOpsPersonality.VignettePresenter.getPathToPlugin

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.VignettePresenter"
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
  "attribute_count": 20, 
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
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO._initToyCollectionOffsets

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO.allYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO.archiveYearsDecreasingIter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO.convertYearToNum

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO.getCollectionKeyForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO.getToyCollectionBytesForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO.getToyCollectionMaxToyID

- Kind: method
- Signature: (cls, year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
}

### HolidayOpsPersonality.YEARS_INFO.getToyCollectionOffsetForYear

- Kind: method
- Signature: (year)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HolidayOpsPersonality.YEARS_INFO"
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
  "callable": true
}

### HolidayOpsPersonality.addBonusMerger

- Kind: function
- Signature: (bonusMergers, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.addBonusReaders

- Kind: function
- Signature: (bonusReaders, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
}

### HolidayOpsPersonality.initScaleformGuiTypes

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.isCelebrityQuest

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.mergeToys

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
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
  "callable": true
}

### HolidayOpsPersonality.readBonusHOToy

- Kind: function
- Signature: (bonus, name, section, eventType, year, checkLimit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerC11nMessageLockAliases

- Kind: function
- Signature: (alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerDynamicPetPromoInfoPresenters

- Kind: function
- Signature: (accessor, presenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerDynamicRandomHangarPresenters

- Kind: function
- Signature: (accessor, presenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerFinancialPackers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHOBonusPackers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHOFormatters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHOLobby

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHONotifications

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHOReplayRecordMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHoPbsProgressionPresenter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHolidayBanner

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHolidayOpsAwardControllers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHolidayOpsBattleRepo

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHolidayOpsBonuses

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHolidayOpsControllers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHolidayOpsSMTypes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHolidayOpsScaleform

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHolidayOpsTextFormatters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHolidayOpsTypes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerHolidayOpsUtilWebAPI

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerLootBoxInfoPage

- Kind: function
- Signature: (validator, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerLootBoxMainView

- Kind: function
- Signature: (validator, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerQuestBuilder

- Kind: function
- Signature: (questBuilder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerShopBuyGold

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerSpecialQuestsCheckers

- Kind: function
- Signature: (name, checker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.registerUmgPresenters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### HolidayOpsPersonality.start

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

- 2026-12-13T12:32:33Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 39 relationships.
