# gui.battle_results.presenters.packers.economics.currency_packers runtime API

- Module: gui.battle_results.presenters.packers.economics.currency_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:16Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.economics.currency_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CurrencyGroup", 
    "CurrencyPacker", 
    "CurrencyRecord", 
    "CurrencyRecordModel", 
    "CurrencyRecordsItemDetailsModel", 
    "CurrencyRecordsItemModel", 
    "DetailedCurrencyPacker", 
    "ICurrencyPacker", 
    "R", 
    "SoftException", 
    "_logger", 
    "fillStringsArray", 
    "first", 
    "logging", 
    "namedtuple", 
    "typing"
  ]
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup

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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CurrencyGroup object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CurrencyGroup object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup"
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup.records

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup"
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker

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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._CurrencyPacker__packValueModel

- Kind: method
- Signature: (valueModel, recordConfig, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._createRecordModel

- Kind: method
- Signature: (cls, battleResults, records, configs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._fillRecords

- Kind: method
- Signature: (cls, recordsModel, battleResults, records, recordsConfigs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._getEarnedConfig

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._getExtractors

- Kind: method
- Signature: (cls, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._getValues

- Kind: method
- Signature: (battleResults, records, configs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._packGroup

- Kind: method
- Signature: (cls, model, records, battleResults, recordsConfigsExtractor, sourceConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord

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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CurrencyRecord object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CurrencyRecord object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.baseAccountValueExtractor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.capsToBeChecked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.currencyType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.detailsValuesExtractors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.modifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.paramName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.premiumAccountValueExtractor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.recordNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.showZeroValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.subtractRecords

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "firstValue", 
    "getFirstValueType", 
    "getLabel", 
    "getSecondValueType", 
    "secondValue", 
    "setLabel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_record_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.firstValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel"
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.getFirstValueType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_record_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_record_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.getSecondValueType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_record_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.secondValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel"
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_record_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getItemName", 
    "getItemValue", 
    "setItemName", 
    "setItemValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_details_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.getItemName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_details_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.getItemValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_details_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.setItemName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_details_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.setItemValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_details_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel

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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getBaseValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getCurrencyType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getDetailedItemRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getDetailedItemRecordsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getParamName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getPremiumValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setBaseValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setCurrencyType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setDetailedItemRecords

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setParamName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setPremiumValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel", 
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

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._createRecordModel

- Kind: method
- Signature: (cls, battleResults, record, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "battleResults", 
      "record", 
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._fillRecords

- Kind: method
- Signature: (cls, recordsModel, battleResults, records, recordsConfigs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker", 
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
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._getEarnedConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._getValues

- Kind: method
- Signature: (battleResults, record, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "battleResults", 
      "record", 
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._packAdditionalValues

- Kind: method
- Signature: (model, battleResults, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "battleResults", 
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._packGroup

- Kind: method
- Signature: (cls, model, records, battleResults, recordsConfigsExtractor, sourceConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker", 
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
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker", 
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
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.ICurrencyPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.economics.currency_packers.ICurrencyPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.ICurrencyPacker", 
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
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.battle_results.presenters.packers.economics.currency_packers._logger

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

### gui.battle_results.presenters.packers.economics.currency_packers.fillStringsArray

- Kind: function
- Signature: (strings, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "strings", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.economics.currency_packers.first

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

### gui.battle_results.presenters.packers.economics.currency_packers.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup._asdict (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup._make (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup._replace (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup.label (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup.records (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._CurrencyPacker__packValueModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._createRecordModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._fillRecords (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._getEarnedConfig (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._packGroup (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker — INHERITS → gui.battle_results.presenters.packers.interfaces.ICurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.getFirstValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.getLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.getSecondValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.setLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.firstValue (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.secondValue (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.getItemName (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.getItemValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.setItemName (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.setItemValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getBaseValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getCurrencyType (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getDetailedItemRecords (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getDetailedItemRecordsType (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getParamName (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getPremiumValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setBaseValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setCurrencyType (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setDetailedItemRecords (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setParamName (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setPremiumValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord._asdict (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord._make (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord._replace (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.baseAccountValueExtractor (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.capsToBeChecked (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.currencyType (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.detailsValuesExtractors (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.label (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.modifiers (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.paramName (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.premiumAccountValueExtractor (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.recordNames (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.showZeroValue (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord — DECLARES_PROPERTY → gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.subtractRecords (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._createRecordModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._fillRecords (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._getEarnedConfig (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._packAdditionalValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._packGroup (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker — INHERITS → gui.battle_results.presenters.packers.interfaces.ICurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.ICurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.currency_packers.ICurrencyPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.ICurrencyPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.currency_packers — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_results.presenters.packers.economics.currency_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:16Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 72 relationships.
