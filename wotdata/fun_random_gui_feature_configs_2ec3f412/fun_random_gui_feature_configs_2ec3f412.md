# fun_random.gui.feature.configs runtime API

- Module: fun_random.gui.feature.configs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:17Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.configs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FunModeConfigurationProvider", 
    "FunSubModeConfigurationProvider", 
    "absolute_import", 
    "common", 
    "initConfigurationsCache", 
    "modes", 
    "providers", 
    "sub_modes"
  ]
}

### fun_random.gui.feature.configs.FunModeConfigurationProvider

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

### fun_random.gui.feature.configs.FunModeConfigurationProvider._getRuntimeConfiguration

- Kind: method
- Signature: (self, settings, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.FunModeConfigurationProvider", 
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

### fun_random.gui.feature.configs.FunModeConfigurationProvider.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.FunModeConfigurationProvider", 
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

### fun_random.gui.feature.configs.FunSubModeConfigurationProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_CONFIGURATION_SCHEMA", 
    "_EMPTY_CONFIGURATION_PATH", 
    "_getRuntimeConfiguration", 
    "getConfigurationModel"
  ], 
  "bases": [
    "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider"
  ]
}

### fun_random.gui.feature.configs.FunSubModeConfigurationProvider._getRuntimeConfiguration

- Kind: method
- Signature: (self, subMode, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.FunSubModeConfigurationProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subMode"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/configs/providers/fun_sub_mode_configuration.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.feature.configs.FunSubModeConfigurationProvider.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.FunSubModeConfigurationProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/configs/providers/fun_sub_mode_configuration.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.configs.initConfigurationsCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/configs/__init__.py", 
    "first_line": 7, 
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

- fun_random.gui.feature.configs.FunModeConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.FunModeConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.feature.configs.FunModeConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.FunModeConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.configs.FunModeConfigurationProvider — INHERITS → fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider (Runtime class __bases__)
- fun_random.gui.feature.configs.FunSubModeConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.FunSubModeConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.feature.configs.FunSubModeConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.FunSubModeConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.configs.FunSubModeConfigurationProvider — INHERITS → fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider (Runtime class __bases__)
- fun_random.gui.feature.configs — IMPORTS → fun_random.gui.feature.configs.common (Runtime module namespace reference)
- fun_random.gui.feature.configs — IMPORTS → fun_random.gui.feature.configs.modes (Runtime module namespace reference)
- fun_random.gui.feature.configs — IMPORTS → fun_random.gui.feature.configs.providers (Runtime module namespace reference)
- fun_random.gui.feature.configs — IMPORTS → fun_random.gui.feature.configs.sub_modes (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:17Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 10 relationships.
