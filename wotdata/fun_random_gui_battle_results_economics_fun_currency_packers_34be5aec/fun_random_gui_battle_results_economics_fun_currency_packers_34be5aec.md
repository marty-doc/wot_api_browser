# fun_random.gui.battle_results.economics.fun_currency_packers runtime API

- Module: fun_random.gui.battle_results.economics.fun_currency_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:10Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### fun_random.gui.battle_results.economics.fun_currency_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CreditsPacker", 
    "CrystalsPacker", 
    "CurrenciesConstants", 
    "CurrencyGroup", 
    "CurrencyPacker", 
    "FunCreditsPacker", 
    "FunCrystalsPacker", 
    "FunGoldPacker", 
    "FunXpPacker", 
    "GOLD_EVENT_PAYMENTS", 
    "R", 
    "XpPacker", 
    "_STR_PATH", 
    "absolute_import", 
    "first", 
    "getAdvertising", 
    "getDirectMoneyRecords", 
    "isPremiumAdvertisingShown", 
    "typing"
  ]
}

### fun_random.gui.battle_results.economics.fun_currency_packers.CreditsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ADDITIONAL", 
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
  ]
}

### fun_random.gui.battle_results.economics.fun_currency_packers.CreditsPacker._getExtractors

- Kind: method
- Signature: (cls, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CreditsPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/credits_packer.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_currency_packers.CrystalsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
  ]
}

### fun_random.gui.battle_results.economics.fun_currency_packers.CrystalsPacker._getExtractors

- Kind: method
- Signature: (cls, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CrystalsPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/crystals_packer.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrenciesConstants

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

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup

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

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup", 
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

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CurrencyGroup object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup", 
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

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CurrencyGroup object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup", 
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

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup"
}

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup.records

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup"
}

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker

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

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._CurrencyPacker__packValueModel

- Kind: method
- Signature: (valueModel, recordConfig, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker", 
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

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._createRecordModel

- Kind: method
- Signature: (cls, battleResults, records, configs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker", 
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

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._fillRecords

- Kind: method
- Signature: (cls, recordsModel, battleResults, records, recordsConfigs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker", 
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

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._getEarnedConfig

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker", 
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

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._getExtractors

- Kind: method
- Signature: (cls, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker", 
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

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._getValues

- Kind: method
- Signature: (battleResults, records, configs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker", 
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

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._packGroup

- Kind: method
- Signature: (cls, model, records, battleResults, recordsConfigsExtractor, sourceConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker", 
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

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker", 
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

### fun_random.gui.battle_results.economics.fun_currency_packers.FunCreditsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.credits_packer.CreditsPacker"
  ]
}

### fun_random.gui.battle_results.economics.fun_currency_packers.FunCreditsPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.FunCreditsPacker", 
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
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_currency_packers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_currency_packers.FunCrystalsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker"
  ]
}

### fun_random.gui.battle_results.economics.fun_currency_packers.FunCrystalsPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.FunCrystalsPacker", 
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
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_currency_packers.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EARNED", 
    "_getExtractors", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
  ]
}

### fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker._getExtractors

- Kind: method
- Signature: (cls, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_currency_packers.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker", 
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
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_currency_packers.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_currency_packers.FunXpPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.xp_packer.XpPacker"
  ]
}

### fun_random.gui.battle_results.economics.fun_currency_packers.FunXpPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.FunXpPacker", 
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
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_currency_packers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_currency_packers.GOLD_EVENT_PAYMENTS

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

### fun_random.gui.battle_results.economics.fun_currency_packers.XpPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_EXTRACTORS", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
  ]
}

### fun_random.gui.battle_results.economics.fun_currency_packers.XpPacker._getExtractors

- Kind: method
- Signature: (cls, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.XpPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/xp_packer.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_currency_packers.first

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

### fun_random.gui.battle_results.economics.fun_currency_packers.getAdvertising

- Kind: function
- Signature: (extractor, record, label, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "extractor", 
      "record", 
      "label", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/pbs_helpers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_currency_packers.getDirectMoneyRecords

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/economics.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.economics.fun_currency_packers.isPremiumAdvertisingShown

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.battle_results.economics.fun_currency_packers.CreditsPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.CreditsPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CreditsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.CrystalsPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.CrystalsPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CrystalsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrenciesConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup._asdict (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup._make (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup._replace (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup — DECLARES_PROPERTY → fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup.label (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup — DECLARES_PROPERTY → fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup.records (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._CurrencyPacker__packValueModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._createRecordModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._fillRecords (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._getEarnedConfig (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._getValues (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._packGroup (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker — INHERITS → gui.battle_results.presenters.packers.interfaces.ICurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunCreditsPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.FunCreditsPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunCreditsPacker — INHERITS → gui.battle_results.presenters.packers.economics.credits_packer.CreditsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunCrystalsPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.FunCrystalsPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunCrystalsPacker — INHERITS → gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunXpPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.FunXpPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunXpPacker — INHERITS → gui.battle_results.presenters.packers.economics.xp_packer.XpPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.XpPacker — DECLARES_METHOD → fun_random.gui.battle_results.economics.fun_currency_packers.XpPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.XpPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- fun_random.gui.battle_results.economics.fun_currency_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:10Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 33 relationships.
