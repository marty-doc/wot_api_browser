# fun_random.gui.battle_results.economics.fun_tmen_xp_packer runtime API

- Module: fun_random.gui.battle_results.economics.fun_tmen_xp_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:10Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AFK_VIOLATION", 
    "CurrenciesConstants", 
    "CurrencyGroup", 
    "CurrencyPacker", 
    "CurrencyRecord", 
    "DESERTER_VIOLATION", 
    "FunTmenXpPacker", 
    "R", 
    "SUICIDE_VIOLATION", 
    "TOTAL_TMEN_XP", 
    "_STR_PATH", 
    "_getTmenXpValue", 
    "absolute_import", 
    "backport", 
    "chain", 
    "first", 
    "getTotalTMenXPToShow", 
    "isPremiumAdvertisingShown", 
    "partial", 
    "typing"
  ]
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.AFK_VIOLATION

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrenciesConstants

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CurrencyGroup(label, records)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "label", 
    "records"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup", 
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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CurrencyGroup object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup", 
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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CurrencyGroup object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup", 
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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup"
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup.records

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup"
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ADDITIONAL", 
    "_CurrencyPacker__packValueModel", 
    "_EARNED", 
    "_EXPENSES", 
    "_EXTRACTORS", 
    "_TOTAL", 
    "_createRecordModel", 
    "_fillRecords", 
    "_getEarnedConfig", 
    "_getExtractors", 
    "_getValues", 
    "_packGroup", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.ICurrencyPacker"
  ]
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._CurrencyPacker__packValueModel

- Kind: method
- Signature: (valueModel, recordConfig, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "valueModel", 
      "recordConfig", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._createRecordModel

- Kind: method
- Signature: (cls, battleResults, records, configs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "battleResults", 
      "records", 
      "configs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._fillRecords

- Kind: method
- Signature: (cls, recordsModel, battleResults, records, recordsConfigs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "recordsModel", 
      "battleResults", 
      "records", 
      "recordsConfigs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._getEarnedConfig

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._getExtractors

- Kind: method
- Signature: (cls, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._getValues

- Kind: method
- Signature: (battleResults, records, configs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "battleResults", 
      "records", 
      "configs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._packGroup

- Kind: method
- Signature: (cls, model, records, battleResults, recordsConfigsExtractor, sourceConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "model", 
      "records", 
      "battleResults", 
      "recordsConfigsExtractor", 
      "sourceConfig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord", 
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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CurrencyRecord object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord", 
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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CurrencyRecord object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord", 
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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.baseAccountValueExtractor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.capsToBeChecked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.currencyType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.detailsValuesExtractors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.paramName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.premiumAccountValueExtractor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.recordNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.showZeroValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.subtractRecords

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.DESERTER_VIOLATION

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EARNED", 
    "_TOTAL", 
    "_getEarnedConfig", 
    "_getExtractors", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
  ]
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker._getEarnedConfig

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_tmen_xp_packer.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker._getExtractors

- Kind: method
- Signature: (cls, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_tmen_xp_packer.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_tmen_xp_packer.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.SUICIDE_VIOLATION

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.TOTAL_TMEN_XP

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer._getTmenXpValue

- Kind: function
- Signature: (records, _, __, tID, xpList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "records", 
      "_", 
      "__", 
      "tID", 
      "xpList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_tmen_xp_packer.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.first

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.getTotalTMenXPToShow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "reusable", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/pbs_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.isPremiumAdvertisingShown

- Kind: function
- Signature: (currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/pbs_helpers.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrenciesConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup._asdict (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup._make (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup._replace (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup — DECLARES_PROPERTY → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup.label (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup — DECLARES_PROPERTY → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup.records (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._CurrencyPacker__packValueModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._createRecordModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._fillRecords (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._getEarnedConfig (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._getValues (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._packGroup (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker — INHERITS → gui.battle_results.presenters.packers.interfaces.ICurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord._asdict (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord._make (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord._replace (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord — DECLARES_PROPERTY → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.baseAccountValueExtractor (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord — DECLARES_PROPERTY → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.capsToBeChecked (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord — DECLARES_PROPERTY → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.currencyType (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord — DECLARES_PROPERTY → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.detailsValuesExtractors (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord — DECLARES_PROPERTY → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.label (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord — DECLARES_PROPERTY → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.modifiers (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord — DECLARES_PROPERTY → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.paramName (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord — DECLARES_PROPERTY → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.premiumAccountValueExtractor (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord — DECLARES_PROPERTY → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.recordNames (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord — DECLARES_PROPERTY → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.showZeroValue (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord — DECLARES_PROPERTY → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.subtractRecords (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker._getEarnedConfig (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:10Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 43 relationships.
