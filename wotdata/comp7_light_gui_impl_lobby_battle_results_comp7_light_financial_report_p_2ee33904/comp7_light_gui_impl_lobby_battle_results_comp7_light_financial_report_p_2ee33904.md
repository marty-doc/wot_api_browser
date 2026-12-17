# comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers runtime API

- Module: comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:02Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "COMP7_LIGHT_DESERTER_VIOLATION", 
    "Comp7LightCreditsStatisticsPacker", 
    "Comp7LightFreeXpDetailsPacker", 
    "Comp7LightXpDetailsPacker", 
    "CreditsStatisticsPacker", 
    "CurrenciesConstants", 
    "CurrencyRecord", 
    "CurrencyRecordsItemModel", 
    "FairplayViolations", 
    "FreeXpDetailsPacker", 
    "R", 
    "ValueModifiers", 
    "XpDetailsPacker", 
    "absolute_import", 
    "common_records", 
    "credits_records", 
    "free_xp_records", 
    "getComp7LightDeserterViolation", 
    "xp_records"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.COMP7_LIGHT_DESERTER_VIOLATION

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "recordNames", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "subtractRecords", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "baseAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "premiumAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "detailsValuesExtractors", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "capsToBeChecked", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "paramName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "label", 
      "type": "_wulf.ResAccessor"
    }, 
    {
      "name": "modifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "showZeroValue", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "currencyType", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.Comp7LightCreditsStatisticsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_EARNED"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.Comp7LightFreeXpDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_EARNED"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.Comp7LightXpDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_EARNED"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getEarnedConfig", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker._getEarnedConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/financial_report_packers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/financial_report_packers.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrenciesConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COMMON_CURRENCY", 
    "CREDITS", 
    "CRYSTAL", 
    "FREE_XP", 
    "GOLD", 
    "MULTY_FREE_XP", 
    "MULTY_XP", 
    "TMEN_XP", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CurrencyRecord(recordNames, subtractRecords, baseAccountValueExtractor, premiumAccountValueExtractor, detailsValuesExtractors, capsToBeChecked, paramName, label, modifiers, showZeroValue, currencyType)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "baseAccountValueExtractor", 
    "capsToBeChecked", 
    "currencyType", 
    "detailsValuesExtractors", 
    "label", 
    "modifiers", 
    "paramName", 
    "premiumAccountValueExtractor", 
    "recordNames", 
    "showZeroValue", 
    "subtractRecords"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CurrencyRecord object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CurrencyRecord object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.baseAccountValueExtractor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.capsToBeChecked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.currencyType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.detailsValuesExtractors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.paramName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.premiumAccountValueExtractor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.recordNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.showZeroValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.subtractRecords

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 81, 
  "attribute_names": [
    "ACHIEVEMENT_CREDITS", 
    "ACHIEVEMENT_FREE_XP", 
    "ACHIEVEMENT_XP", 
    "ADDITIONAL_BONUS_FREE_XP", 
    "ADDITIONAL_BONUS_XP", 
    "AFK_VIOLATION", 
    "AOGAS_FACTOR", 
    "AUTO_EQUIP_CREDITS", 
    "AUTO_EQUIP_CRYSTALS", 
    "AUTO_LOAD_CREDITS", 
    "AUTO_REPAIR_CREDITS", 
    "BASE_EARNED_CREDITS", 
    "BATTLE_PAYMENTS_CREDITS", 
    "BOOSTERS_CREDITS", 
    "BOOSTERS_FREE_XP", 
    "BOOSTERS_XP", 
    "COMMON_CURRENCY", 
    "CREDITS", 
    "CRYSTAL", 
    "DESERTER_VIOLATION", 
    "EVENT_CRYSTALS", 
    "EVENT_FREE_XP", 
    "EVENT_PAYMENTS_CREDITS", 
    "EVENT_XP", 
    "FIRST_WIN_FREE_XP", 
    "FIRST_WIN_XP", 
    "FREE_XP", 
    "FREE_XP_PIGGY_BANK", 
    "FRIENDLY_FIRE_COMPENSATION_CREDITS", 
    "FRIENDLY_FIRE_PENALTY_CREDITS", 
    "FRIENDLY_FIRE_PENALTY_XP", 
    "GOLD", 
    "GOLD_EVENT_PAYMENTS", 
    "GOLD_PIGGY_BANK", 
    "HOLIDAY_OPS_CREDITS", 
    "HOLIDAY_OPS_FREE_XP", 
    "HOLIDAY_OPS_XP", 
    "IGR_BONUS_FREE_XP", 
    "IGR_BONUS_XP", 
    "INTERMEDIATE_TOTAL_CREDITS", 
    "INTERMEDIATE_TOTAL_GOLD", 
    "MILITARY_MANEUVERS_FREE_XP", 
    "ORIGINAL_CRYSTALS", 
    "ORIGINAL_FREE_XP", 
    "ORIGINAL_XP", 
    "PET_SYSTEM_BONUS_CREDITS", 
    "PET_SYSTEM_BONUS_XP", 
    "PIGGY_BANK_CREDITS", 
    "PREMIUM_VEHICLE_FREE_XP", 
    "PREMIUM_VEHICLE_XP", 
    "REFERRAL_BONUS_CREDITS", 
    "REFERRAL_BONUS_XP", 
    "SQUAD_BONUS_CREDITS", 
    "SQUAD_BONUS_XP", 
    "SQUAD_PENALTY_XP", 
    "SUICIDE_VIOLATION", 
    "TACTICAL_TRAINING_XP", 
    "TOTAL_CREDITS", 
    "TOTAL_CRYSTALS", 
    "TOTAL_FREE_XP", 
    "TOTAL_GOLD", 
    "TOTAL_XP", 
    "WOT_PLUS_BONUS_CREDITS", 
    "WOT_PLUS_BONUS_FREE_XP", 
    "WOT_PLUS_BONUS_XP", 
    "WOT_PLUS_PRO_BOOST_CREDITS", 
    "WOT_PLUS_PRO_BOOST_FREE_XP", 
    "WOT_PLUS_PRO_BOOST_XP", 
    "XP_COST", 
    "_initialize", 
    "getBaseValue", 
    "getCurrencyType", 
    "getDetailedItemRecords", 
    "getDetailedItemRecordsType", 
    "getParamName", 
    "getPremiumValue", 
    "setBaseValue", 
    "setCurrencyType", 
    "setDetailedItemRecords", 
    "setParamName", 
    "setPremiumValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getBaseValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getCurrencyType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getDetailedItemRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getDetailedItemRecordsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getParamName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getPremiumValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setBaseValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setCurrencyType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setDetailedItemRecords

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setParamName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setPremiumValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AFK", 
    "AFK_NO_WARNING_MSG", 
    "BR_DESERTER", 
    "COMP7_DESERTER", 
    "COMP7_DESERTER_NO_WARNING_MSG", 
    "COMP7_LIGHT_DESERTER", 
    "DESERTER", 
    "EPIC_DESERTER", 
    "EVENT_AFK", 
    "EVENT_DESERTER", 
    "FUN_RANDOM_AFK", 
    "FUN_RANDOM_AFK_NO_WARNING_MSG", 
    "FUN_RANDOM_DESERTER", 
    "GRINCH_AFK", 
    "GRINCH_DESERTER", 
    "LS_AFK", 
    "LS_AFK_WARNING_MSG", 
    "LS_DESERTER", 
    "SUICIDE", 
    "_FairplayViolations__type2violations", 
    "_FairplayViolations__violation2type", 
    "getViolationType", 
    "getViolationsByType", 
    "setViolationType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations.getViolationType

- Kind: method
- Signature: (cls, violationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "violationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations.getViolationsByType

- Kind: method
- Signature: (cls, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "violationType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations.setViolationType

- Kind: method
- Signature: (cls, violationName, violationType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "violationName", 
      "violationType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/fairplay_violation_types.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getEarnedConfig", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker._getEarnedConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/financial_report_packers.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/financial_report_packers.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.ValueModifiers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ADD", 
    "MUL", 
    "PROCENT", 
    "SHOW_NEGATIVE_IMPACT", 
    "SUB", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getEarnedConfig", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker._getEarnedConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/financial_report_packers.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/financial_report_packers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.getComp7LightDeserterViolation

- Kind: function
- Signature: (_, __, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "_", 
      "__", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/comp7_light_financial_report_packers.py", 
    "first_line": 15, 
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

- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.Comp7LightCreditsStatisticsPacker — INHERITS → gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.Comp7LightFreeXpDetailsPacker — INHERITS → gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.Comp7LightXpDetailsPacker — INHERITS → gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker._getEarnedConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker._getExtractors (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrenciesConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getBaseValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getCurrencyType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getDetailedItemRecords (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getDetailedItemRecordsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getParamName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getPremiumValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setBaseValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setCurrencyType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setDetailedItemRecords (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setParamName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setPremiumValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord._asdict (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord._make (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord._replace (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.baseAccountValueExtractor (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.capsToBeChecked (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.currencyType (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.detailsValuesExtractors (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.label (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.modifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.paramName (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.premiumAccountValueExtractor (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.recordNames (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.showZeroValue (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.subtractRecords (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations.getViolationType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations.getViolationsByType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations.setViolationType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker._getEarnedConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker._getExtractors (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.ValueModifiers — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker._getEarnedConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker._getExtractors (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers — IMPORTS → gui.battle_results.presenters.packers.economics.common_records (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers — IMPORTS → gui.battle_results.presenters.packers.economics.credits_records (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers — IMPORTS → gui.battle_results.presenters.packers.economics.free_xp_records (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers — IMPORTS → gui.battle_results.presenters.packers.economics.xp_records (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:02Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 51 relationships.
