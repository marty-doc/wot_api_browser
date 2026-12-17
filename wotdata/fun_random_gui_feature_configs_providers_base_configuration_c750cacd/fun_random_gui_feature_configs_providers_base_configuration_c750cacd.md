# fun_random.gui.feature.configs.providers.base_configuration runtime API

- Module: fun_random.gui.feature.configs.providers.base_configuration
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:19Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.configs.providers.base_configuration

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FunBaseConfigurationProvider", 
    "ResMgr", 
    "SoftException", 
    "absolute_import", 
    "copy", 
    "deepMergeDicts", 
    "g_configurationsCache", 
    "schemas", 
    "section2dict", 
    "typing"
  ]
}

### fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CONFIGURATION_SCHEMA", 
    "_EMPTY_CONFIGURATION_PATH", 
    "_getRuntimeConfiguration", 
    "getConfigurationByPath", 
    "getConfigurationModel", 
    "initConfigurationsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider._getRuntimeConfiguration

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/configs/providers/base_configuration.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider.getConfigurationByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "configPath", 
      "overridesPath"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/configs/providers/base_configuration.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/configs/providers/base_configuration.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider.initConfigurationsCache

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/configs/providers/base_configuration.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.configs.providers.base_configuration.SoftException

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

### fun_random.gui.feature.configs.providers.base_configuration.deepMergeDicts

- Kind: function
- Signature: (destination, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "destination", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 475, 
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

- fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider.getConfigurationByPath (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider.initConfigurationsCache (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.configs.providers.base_configuration.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- fun_random.gui.feature.configs.providers.base_configuration — IMPORTS → ResMgr (Runtime module namespace reference)
- fun_random.gui.feature.configs.providers.base_configuration — IMPORTS → copy (Runtime module namespace reference)
- fun_random.gui.feature.configs.providers.base_configuration — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- fun_random.gui.feature.configs.providers.base_configuration — IMPORTS → section2dict (Runtime module namespace reference)
- fun_random.gui.feature.configs.providers.base_configuration — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:19Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 11 relationships.
