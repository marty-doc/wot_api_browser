# fun_random.gui.feature.configs.providers.fun_sub_mode_configuration runtime API

- Module: fun_random.gui.feature.configs.providers.fun_sub_mode_configuration
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:52Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.configs.providers.fun_sub_mode_configuration

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "FunBaseConfigurationProvider", 
    "FunSubModeConfigurationProvider", 
    "absolute_import", 
    "funSubModeCompositeConfigurationSchema", 
    "typing"
  ]
}

### fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider._getRuntimeConfiguration

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider"
}

### fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider.getConfigurationByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider"
}

### fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider"
}

### fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider.initConfigurationsCache

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider"
}

### fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunSubModeConfigurationProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunSubModeConfigurationProvider._getRuntimeConfiguration

- Kind: method
- Signature: (self, subMode, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunSubModeConfigurationProvider"
}

### fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunSubModeConfigurationProvider.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunSubModeConfigurationProvider"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider.getConfigurationByPath (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider.initConfigurationsCache (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunBaseConfigurationProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunSubModeConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunSubModeConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunSubModeConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunSubModeConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.configs.providers.fun_sub_mode_configuration.FunSubModeConfigurationProvider — INHERITS → fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider (Runtime class __bases__)
- fun_random.gui.feature.configs.providers.fun_sub_mode_configuration — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:05Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.
