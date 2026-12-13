# gui.battle_results.presenters.packers.economics.financial_report_packers runtime API

- Module: gui.battle_results.presenters.packers.economics.financial_report_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:56Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.economics.financial_report_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AUTO_EQUIP_CRYSTALS", 
    "CreditsStatisticsPacker", 
    "CrystalsDetailsPacker", 
    "DetailedCurrencyPacker", 
    "EVENT_CRYSTALS", 
    "FreeXpDetailsPacker", 
    "GoldStatisticsPacker", 
    "ORIGINAL_CRYSTALS", 
    "TOTAL_CRYSTALS", 
    "XpDetailsPacker", 
    "collectCreditsStatisticsPacker", 
    "collectEarnedXpDetailsPacker", 
    "collectFreeXpDetailsPacker", 
    "common_records", 
    "credits_records", 
    "free_xp_records", 
    "getDirectFreeXpRecords", 
    "getDirectMoneyRecords", 
    "getDirectXpRecords", 
    "gold_records", 
    "xp_records"
  ]
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.AUTO_EQUIP_CRYSTALS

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

### gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker._getEarnedConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.CrystalsDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.CrystalsDetailsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.CrystalsDetailsPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_EXTRACTORS", 
    "_TOTAL", 
    "_createRecordModel", 
    "_fillRecords", 
    "_getEarnedConfig", 
    "_getExtractors", 
    "_getValues", 
    "_packAdditionalValues", 
    "_packGroup", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.ICurrencyPacker"
  ]
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._createRecordModel

- Kind: method
- Signature: (cls, battleResults, record, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._fillRecords

- Kind: method
- Signature: (cls, recordsModel, battleResults, records, recordsConfigs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._getEarnedConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._getValues

- Kind: method
- Signature: (battleResults, record, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._packAdditionalValues

- Kind: method
- Signature: (model, battleResults, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._packGroup

- Kind: method
- Signature: (cls, model, records, battleResults, recordsConfigsExtractor, sourceConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.EVENT_CRYSTALS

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

### gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker._getEarnedConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.GoldStatisticsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.GoldStatisticsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.GoldStatisticsPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.ORIGINAL_CRYSTALS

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

### gui.battle_results.presenters.packers.economics.financial_report_packers.TOTAL_CRYSTALS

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

### gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker._getEarnedConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker"
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.collectCreditsStatisticsPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.collectEarnedXpDetailsPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.collectFreeXpDetailsPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.getDirectFreeXpRecords

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.getDirectMoneyRecords

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.financial_report_packers.getDirectXpRecords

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

- gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker._getEarnedConfig (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.financial_report_packers.CrystalsDetailsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.CrystalsDetailsPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.CrystalsDetailsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._createRecordModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._fillRecords (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._getEarnedConfig (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._packAdditionalValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._packGroup (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker — INHERITS → gui.battle_results.presenters.packers.interfaces.ICurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker._getEarnedConfig (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.financial_report_packers.GoldStatisticsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.GoldStatisticsPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.GoldStatisticsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker._getEarnedConfig (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.financial_report_packers — EXPOSES_RUNTIME_INSTANCE → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.financial_report_packers — IMPORTS → gui.battle_results.presenters.packers.economics.common_records (Runtime module namespace reference)
- gui.battle_results.presenters.packers.economics.financial_report_packers — IMPORTS → gui.battle_results.presenters.packers.economics.credits_records (Runtime module namespace reference)
- gui.battle_results.presenters.packers.economics.financial_report_packers — IMPORTS → gui.battle_results.presenters.packers.economics.free_xp_records (Runtime module namespace reference)
- gui.battle_results.presenters.packers.economics.financial_report_packers — IMPORTS → gui.battle_results.presenters.packers.economics.gold_records (Runtime module namespace reference)
- gui.battle_results.presenters.packers.economics.financial_report_packers — IMPORTS → gui.battle_results.presenters.packers.economics.xp_records (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:56Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 31 relationships.
