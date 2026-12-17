# helpers.log.config runtime API

- Module: helpers.log.config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:41Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### helpers.log.config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 2, 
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
  "owner_class": "helpers.log.config.LogConfigurator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "convertor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/log/config.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.log.config.LogConfigurator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.log.config.LogConfigurator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/log/config.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "key", 
      "ctx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/log/config.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.log.config.readXMLConfig

- Kind: function
- Signature: (filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filename"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/log/config.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.log.config.setupFromXML

- Kind: function
- Signature: (envKey=PY_LOGGING_CFG, filename=logging.xml, level=20)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "envKey", 
      "filename", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "PY_LOGGING_CFG", 
      "logging.xml", 
      "20"
    ], 
    "filename": "scripts/client/helpers/log/config.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.log.config.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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

- 2026-12-17T12:50:41Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
