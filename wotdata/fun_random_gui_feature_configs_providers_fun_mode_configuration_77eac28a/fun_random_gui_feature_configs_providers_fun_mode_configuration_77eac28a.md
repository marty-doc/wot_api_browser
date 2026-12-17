# fun_random.gui.feature.configs.providers.fun_mode_configuration runtime API

- Module: fun_random.gui.feature.configs.providers.fun_mode_configuration
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:19Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.configs.providers.fun_mode_configuration

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FunBaseConfigurationProvider", 
    "FunModeConfigurationProvider", 
    "absolute_import", 
    "collectModeAssetsPackConfigPath", 
    "deepMergeDicts", 
    "funModeCompositeConfigurationSchema", 
    "typing"
  ]
}

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider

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

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider._getRuntimeConfiguration

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider", 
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

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider.getConfigurationByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider", 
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

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider", 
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

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider.initConfigurationsCache

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider", 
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

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CONFIGURATION_SCHEMA", 
    "_EMPTY_CONFIGURATION_PATH", 
    "_UNDEFINED_ASSETS_PACK_PATH", 
    "_getRuntimeConfiguration", 
    "getConfigurationModel"
  ], 
  "bases": [
    "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider"
  ]
}

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider._getRuntimeConfiguration

- Kind: method
- Signature: (self, settings, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/configs/providers/fun_mode_configuration.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/configs/providers/fun_mode_configuration.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.configs.providers.fun_mode_configuration.collectModeAssetsPackConfigPath

- Kind: function
- Signature: (assetsPointer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "assetsPointer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.configs.providers.fun_mode_configuration.deepMergeDicts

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

- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider.getConfigurationByPath (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider.initConfigurationsCache (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunBaseConfigurationProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_mode_configuration.FunModeConfigurationProvider — INHERITS → fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider (Runtime class __bases__)
- fun_random.gui.feature.configs.providers.fun_mode_configuration — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:19Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 9 relationships.
