# open_bundle.helpers.bonuses.bonus_layout_config runtime API

- Module: open_bundle.helpers.bonuses.bonus_layout_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:10:49Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### open_bundle.helpers.bonuses.bonus_layout_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BonusLayoutConfig", 
    "BonusesHelper", 
    "BonusesLayoutAttrs", 
    "ResMgr", 
    "_DEFAULT_VISIBILITY", 
    "_LEAST_PRIORITY_VALUE", 
    "_PRIORITY_CONFIG_FILE", 
    "_parseOverride", 
    "_parseSectionValues", 
    "_parseSections", 
    "_xml", 
    "absolute_import", 
    "viewitems"
  ]
}

### open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BonusLayoutConfig__getParameter", 
    "_BonusLayoutConfig__loadLayout", 
    "clear", 
    "getIsVisible", 
    "getPriority", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig._BonusLayoutConfig__getParameter

- Kind: method
- Signature: (self, parameterType, default, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "parameterType", 
      "default", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_layout_config.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig._BonusLayoutConfig__loadLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_layout_config.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_layout_config.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig.getIsVisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_layout_config.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig.getPriority

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_layout_config.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_layout_config.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BonusesHelper__getSubType", 
    "_BonusesHelper__getValue", 
    "_BonusesHelper__selectGetter", 
    "getParameter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper._BonusesHelper__getSubType

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper._BonusesHelper__getValue

- Kind: method
- Signature: (cls, bonus, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper._BonusesHelper__selectGetter

- Kind: method
- Signature: (bonus, getters, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonus", 
      "getters", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper.getParameter

- Kind: method
- Signature: (cls, bonus, source, parameter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source", 
      "parameter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_layout_config.BonusesLayoutAttrs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BONUSES", 
    "DEFAULT", 
    "ID", 
    "MAIN", 
    "OVERRIDE", 
    "PRIORITY", 
    "VISIBILITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.helpers.bonuses.bonus_layout_config._DEFAULT_VISIBILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### open_bundle.helpers.bonuses.bonus_layout_config._LEAST_PRIORITY_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### open_bundle.helpers.bonuses.bonus_layout_config._PRIORITY_CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### open_bundle.helpers.bonuses.bonus_layout_config._parseOverride

- Kind: function
- Signature: (storage, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "storage", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_layout_config.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_layout_config._parseSectionValues

- Kind: function
- Signature: (storage, name, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "storage", 
      "name", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_layout_config.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_layout_config._parseSections

- Kind: function
- Signature: (section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonus_layout_config.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonus_layout_config.viewitems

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
    "first_line": 272, 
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

- open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig._BonusLayoutConfig__getParameter (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig._BonusLayoutConfig__loadLayout (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig.clear (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig.getIsVisible (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig.getPriority (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig.init (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_layout_config.BonusLayoutConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper._BonusesHelper__getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper._BonusesHelper__getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper._BonusesHelper__selectGetter (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper — DECLARES_METHOD → open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper.getParameter (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonus_layout_config.BonusesHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_layout_config.BonusesLayoutAttrs — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonus_layout_config — IMPORTS → ResMgr (Runtime module namespace reference)
- open_bundle.helpers.bonuses.bonus_layout_config — IMPORTS → items._xml (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:10:49Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 15 relationships.
