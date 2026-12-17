# gui.battle_results.presenters.packers.economics.crystals_packer runtime API

- Module: gui.battle_results.presenters.packers.economics.crystals_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:15Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.economics.crystals_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AUTO_EQUIP_CRYSTALS", 
    "CrystalsPacker", 
    "CurrencyGroup", 
    "CurrencyPacker", 
    "EVENT_CRYSTALS", 
    "ORIGINAL_CRYSTALS", 
    "R", 
    "TOTAL_CRYSTALS", 
    "_STR_PATH"
  ]
}

### gui.battle_results.presenters.packers.economics.crystals_packer.AUTO_EQUIP_CRYSTALS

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

### gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker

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

### gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker._getExtractors

- Kind: method
- Signature: (cls, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker", 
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

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup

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

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup", 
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

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CurrencyGroup object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup", 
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

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CurrencyGroup object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup", 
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

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup"
}

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup.records

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup"
}

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker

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

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._CurrencyPacker__packValueModel

- Kind: method
- Signature: (valueModel, recordConfig, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._createRecordModel

- Kind: method
- Signature: (cls, battleResults, records, configs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._fillRecords

- Kind: method
- Signature: (cls, recordsModel, battleResults, records, recordsConfigs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._getEarnedConfig

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._getExtractors

- Kind: method
- Signature: (cls, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._getValues

- Kind: method
- Signature: (battleResults, records, configs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._packGroup

- Kind: method
- Signature: (cls, model, records, battleResults, recordsConfigsExtractor, sourceConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.crystals_packer.EVENT_CRYSTALS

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

### gui.battle_results.presenters.packers.economics.crystals_packer.ORIGINAL_CRYSTALS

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

### gui.battle_results.presenters.packers.economics.crystals_packer.TOTAL_CRYSTALS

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup._asdict (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup._make (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup._replace (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup.label (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup.records (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._CurrencyPacker__packValueModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._createRecordModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._fillRecords (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._getEarnedConfig (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._packGroup (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker — INHERITS → gui.battle_results.presenters.packers.interfaces.ICurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.crystals_packer — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:15Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
