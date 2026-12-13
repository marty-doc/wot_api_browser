# helpers.log.config runtime API

- Module: helpers.log.config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:20Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### helpers.log.config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BWLogging", 
    "ENV_KEY", 
    "LogConfigurator", 
    "XML_CFG_FILE", 
    "_readConfigItem", 
    "absolute_import", 
    "handlers", 
    "hooks", 
    "logging", 
    "os", 
    "readXMLConfig", 
    "resource_helper", 
    "setupFromXML", 
    "viewvalues"
  ]
}

### helpers.log.config.ENV_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.log.config.LogConfigurator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_clearConvertor", 
    "clear"
  ], 
  "bases": [
    "logging.config.DictConfigurator"
  ]
}

### helpers.log.config.LogConfigurator._clearConvertor

- Kind: method
- Signature: (cls, convertor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.log.config.LogConfigurator"
}

### helpers.log.config.LogConfigurator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.log.config.LogConfigurator"
}

### helpers.log.config.XML_CFG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.log.config._readConfigItem

- Kind: function
- Signature: (key, ctx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.log.config.readXMLConfig

- Kind: function
- Signature: (filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.log.config.setupFromXML

- Kind: function
- Signature: (envKey=PY_LOGGING_CFG, filename=logging.xml, level=20)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.log.config.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- helpers.log.config.LogConfigurator — DECLARES_METHOD → helpers.log.config.LogConfigurator._clearConvertor (Runtime class dictionary)
- helpers.log.config.LogConfigurator — DECLARES_METHOD → helpers.log.config.LogConfigurator.clear (Runtime class dictionary)
- helpers.log.config.LogConfigurator — INHERITS → logging.config.DictConfigurator (Runtime class __bases__)
- helpers.log.config — IMPORTS → BWLogging (Runtime module namespace reference)
- helpers.log.config — IMPORTS → helpers.log.handlers (Runtime module namespace reference)
- helpers.log.config — IMPORTS → helpers.log.hooks (Runtime module namespace reference)
- helpers.log.config — IMPORTS → logging (Runtime module namespace reference)
- helpers.log.config — IMPORTS → os (Runtime module namespace reference)
- helpers.log.config — IMPORTS → resource_helper (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:20Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
