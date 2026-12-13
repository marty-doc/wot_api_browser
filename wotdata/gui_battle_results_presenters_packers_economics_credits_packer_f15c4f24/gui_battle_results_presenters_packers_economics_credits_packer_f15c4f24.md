# gui.battle_results.presenters.packers.economics.credits_packer runtime API

- Module: gui.battle_results.presenters.packers.economics.credits_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:55Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.economics.credits_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AFK_VIOLATION", 
    "AOGAS_FACTOR", 
    "CreditsPacker", 
    "CurrencyGroup", 
    "CurrencyPacker", 
    "DESERTER_VIOLATION", 
    "GOLD_EVENT_PAYMENTS", 
    "GOLD_PIGGY_BANK", 
    "R", 
    "SUICIDE_VIOLATION", 
    "_STR_PATH", 
    "credits_records", 
    "getDirectMoneyRecords"
  ]
}

### gui.battle_results.presenters.packers.economics.credits_packer.AFK_VIOLATION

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

### gui.battle_results.presenters.packers.economics.credits_packer.AOGAS_FACTOR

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

### gui.battle_results.presenters.packers.economics.credits_packer.CreditsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.battle_results.presenters.packers.economics.credits_packer.CreditsPacker._getExtractors

- Kind: method
- Signature: (cls, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.credits_packer.CreditsPacker"
}

### gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CurrencyGroup(label, records)

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup"
}

### gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CurrencyGroup object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup"
}

### gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CurrencyGroup object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup"
}

### gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup"
}

### gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup.records

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup"
}

### gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker._CurrencyPacker__packValueModel

- Kind: method
- Signature: (valueModel, recordConfig, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker._createRecordModel

- Kind: method
- Signature: (cls, battleResults, records, configs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker._fillRecords

- Kind: method
- Signature: (cls, recordsModel, battleResults, records, recordsConfigs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker._getEarnedConfig

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker._getExtractors

- Kind: method
- Signature: (cls, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker._getValues

- Kind: method
- Signature: (battleResults, records, configs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker._packGroup

- Kind: method
- Signature: (cls, model, records, battleResults, recordsConfigsExtractor, sourceConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.credits_packer.DESERTER_VIOLATION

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

### gui.battle_results.presenters.packers.economics.credits_packer.GOLD_EVENT_PAYMENTS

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

### gui.battle_results.presenters.packers.economics.credits_packer.GOLD_PIGGY_BANK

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

### gui.battle_results.presenters.packers.economics.credits_packer.SUICIDE_VIOLATION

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

### gui.battle_results.presenters.packers.economics.credits_packer.getDirectMoneyRecords

- Kind: function
- Signature: (reusable)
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

- gui.battle_results.presenters.packers.economics.credits_packer.CreditsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.credits_packer.CreditsPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.credits_packer.CreditsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup._asdict (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup._make (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup._replace (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup.label (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup.records (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.credits_packer.CurrencyGroup — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker._CurrencyPacker__packValueModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker._createRecordModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker._fillRecords (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker._getEarnedConfig (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker._getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker._packGroup (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.credits_packer.CurrencyPacker — INHERITS → gui.battle_results.presenters.packers.interfaces.ICurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.credits_packer — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.credits_packer — IMPORTS → gui.battle_results.presenters.packers.economics.credits_records (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:55Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 24 relationships.
