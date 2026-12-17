# dynamic_currencies runtime API

- Module: dynamic_currencies
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:24Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### dynamic_currencies

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Dict", 
    "DynamicCurrenciesData", 
    "absolute_import", 
    "g_dynamicCurrenciesData", 
    "getCurrencyCD", 
    "md5"
  ]
}

### dynamic_currencies.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### dynamic_currencies.DynamicCurrenciesData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getData", 
    "isCurrencyCodeCorrect", 
    "loaded", 
    "replaceData", 
    "setData"
  ], 
  "bases": []
}

### dynamic_currencies.DynamicCurrenciesData.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dynamic_currencies.DynamicCurrenciesData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dynamic_currencies.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dynamic_currencies.DynamicCurrenciesData.isCurrencyCodeCorrect

- Kind: method
- Signature: (self, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dynamic_currencies.DynamicCurrenciesData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currencyCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dynamic_currencies.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dynamic_currencies.DynamicCurrenciesData.loaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dynamic_currencies.DynamicCurrenciesData"
}

### dynamic_currencies.DynamicCurrenciesData.replaceData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dynamic_currencies.DynamicCurrenciesData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dynamic_currencies.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dynamic_currencies.DynamicCurrenciesData.setData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dynamic_currencies.DynamicCurrenciesData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dynamic_currencies.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dynamic_currencies.getCurrencyCD

- Kind: function
- Signature: (currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "currencyCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dynamic_currencies.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dynamic_currencies.md5

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Returns a md5 hash object; optionally initialized with a string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Returns a md5 hash object; optionally initialized with a string", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- dynamic_currencies.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- dynamic_currencies.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- dynamic_currencies.DynamicCurrenciesData — DECLARES_METHOD → dynamic_currencies.DynamicCurrenciesData.getData (Runtime class dictionary)
- dynamic_currencies.DynamicCurrenciesData — DECLARES_METHOD → dynamic_currencies.DynamicCurrenciesData.isCurrencyCodeCorrect (Runtime class dictionary)
- dynamic_currencies.DynamicCurrenciesData — DECLARES_METHOD → dynamic_currencies.DynamicCurrenciesData.replaceData (Runtime class dictionary)
- dynamic_currencies.DynamicCurrenciesData — DECLARES_METHOD → dynamic_currencies.DynamicCurrenciesData.setData (Runtime class dictionary)
- dynamic_currencies.DynamicCurrenciesData — DECLARES_PROPERTY → dynamic_currencies.DynamicCurrenciesData.loaded (Runtime property descriptor)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:24Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 7 relationships.
