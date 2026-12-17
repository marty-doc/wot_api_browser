# persistent_data_cache.configs runtime API

- Module: persistent_data_cache.configs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:12Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### persistent_data_cache.configs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "HAS_DEV_RESOURCES", 
    "PDCSettingsModel", 
    "PDC_SETTINGS_KEY", 
    "absolute_import", 
    "createPDCSettings", 
    "fields", 
    "models", 
    "parse", 
    "pdcSettingsSchema", 
    "schemas", 
    "typing"
  ]
}

### persistent_data_cache.configs.HAS_DEV_RESOURCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### persistent_data_cache.configs.PDCSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_reprArgs", 
    "devEnabled", 
    "enabled", 
    "useThread"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### persistent_data_cache.configs.PDCSettingsModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.configs.PDCSettingsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/persistent_data_cache/configs.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.configs.PDC_SETTINGS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### persistent_data_cache.configs.createPDCSettings

- Kind: function
- Signature: (scriptsConfig, engineConfig, userPreferences)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "scriptsConfig", 
      "engineConfig", 
      "userPreferences"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/persistent_data_cache/configs.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.configs.parse

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "data", 
      "readers", 
      "normalizeValues"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/section2dict.py", 
    "first_line": 56, 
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

- persistent_data_cache.configs.PDCSettingsModel — DECLARES_METHOD → persistent_data_cache.configs.PDCSettingsModel._reprArgs (Runtime class dictionary)
- persistent_data_cache.configs.PDCSettingsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- persistent_data_cache.configs — IMPORTS → dict2model.fields (Runtime module namespace reference)
- persistent_data_cache.configs — IMPORTS → dict2model.models (Runtime module namespace reference)
- persistent_data_cache.configs — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- persistent_data_cache.configs — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:12Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
