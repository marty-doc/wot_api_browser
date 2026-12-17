# gui.impl.lobby.common.bonuses_layout_config_reader runtime API

- Module: gui.impl.lobby.common.bonuses_layout_config_reader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:18Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.impl.lobby.common.bonuses_layout_config_reader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BonusesLayout", 
    "BonusesLayoutAttrs", 
    "BonusesLayoutHelper", 
    "ResMgr", 
    "_DEFAULT_VISIBILITY", 
    "_LEAST_PRIORITY_VALUE", 
    "_xml", 
    "absolute_import", 
    "viewitems"
  ]
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BonusesLayout__getParameter", 
    "_BonusesLayout__loadLayout", 
    "_parseOverride", 
    "_parseSectionValues", 
    "_parseSections", 
    "fini", 
    "getIsVisible", 
    "getPriority", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout._BonusesLayout__getParameter

- Kind: method
- Signature: (self, parameterType, default, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout", 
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
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout._BonusesLayout__loadLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout._parseOverride

- Kind: method
- Signature: (self, storage, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "storage", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout._parseSectionValues

- Kind: method
- Signature: (self, storage, name, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "storage", 
      "name", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout._parseSections

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout.getIsVisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout", 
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
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout.getPriority

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout", 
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
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_config_reader.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutAttrs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BONUSES", 
    "DEFAULT", 
    "ID", 
    "MAIN", 
    "OVERRIDE", 
    "PRIORITY", 
    "RARITY", 
    "VISIBILITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BonusesLayoutHelper__getSubType", 
    "_BonusesLayoutHelper__getValue", 
    "_BonusesLayoutHelper__selectGetter", 
    "getParameter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper._BonusesLayoutHelper__getSubType

- Kind: method
- Signature: (cls, bonus, subTypeGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "subTypeGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_helpers.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper._BonusesLayoutHelper__getValue

- Kind: method
- Signature: (cls, bonus, source, valueGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source", 
      "valueGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_helpers.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper._BonusesLayoutHelper__selectGetter

- Kind: method
- Signature: (bonus, getters, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonus", 
      "getters", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_helpers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper.getParameter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source", 
      "parameter", 
      "subTypeGetter", 
      "valueGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/bonuses_layout_helpers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.bonuses_layout_config_reader._DEFAULT_VISIBILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.common.bonuses_layout_config_reader._LEAST_PRIORITY_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.common.bonuses_layout_config_reader.viewitems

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

- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutAttrs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper._BonusesLayoutHelper__getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper._BonusesLayoutHelper__getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper._BonusesLayoutHelper__selectGetter (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper.getParameter (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayoutHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout._BonusesLayout__getParameter (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout._BonusesLayout__loadLayout (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout._parseOverride (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout._parseSectionValues (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout._parseSections (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout.fini (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout.getIsVisible (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout.getPriority (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout.init (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_config_reader.BonusesLayout — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_config_reader — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.impl.lobby.common.bonuses_layout_config_reader — IMPORTS → items._xml (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:18Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 18 relationships.
