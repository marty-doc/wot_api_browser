# battle_modifiers.gui.feature.modifiers_data_provider runtime API

- Module: battle_modifiers.gui.feature.modifiers_data_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:26Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### battle_modifiers.gui.feature.modifiers_data_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Any", 
    "BattleModifiers", 
    "GameplayImpact", 
    "ModifiersDataProvider", 
    "TYPE_CHECKING", 
    "Tuple", 
    "absolute_import"
  ]
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers._BattleModifiers__makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers._initFromConfig

- Kind: method
- Signature: (self, config, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.clearConstantsModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.clearVehicleModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.descr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "31"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.domain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.get

- Kind: method
- Signature: (self, paramId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getConstantsModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getConstantsOriginal

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getVehicleModification

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getVsePlansByAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aspect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.haveDomain

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "domain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.haveScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.retrieveDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descr", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "31"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.scope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.GameplayImpact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "HIDDEN", 
    "ID_TO_NAME", 
    "NAMES", 
    "NAME_TO_ID", 
    "NEGATIVE", 
    "POSITIVE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ModifiersDataProvider__domains", 
    "_ModifiersDataProvider__modifiers", 
    "_ModifiersDataProvider__modifiersByDomain", 
    "_readClientDomain", 
    "getDomainModifiers", 
    "getDomains", 
    "getModifiers", 
    "isHiddenModifier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider._readClientDomain

- Kind: method
- Signature: (self, modifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.getDomainModifiers

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "domain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.getDomains

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.getModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.isHiddenModifier

- Kind: method
- Signature: (cls, mod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mod"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/client/battle_modifiers/gui/feature/modifiers_data_provider.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers.gui.feature.modifiers_data_provider.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers.gui.feature.modifiers_data_provider.Tuple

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
    "__builtin__.tuple"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers._initFromConfig (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers._initFromDescr (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.descr (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.domain (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.get (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getConstantsModification (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getVehicleModification (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.haveDomain (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.haveScope (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.id (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.retrieveDescr (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers.scope (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — INHERITS → battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- battle_modifiers.gui.feature.modifiers_data_provider.BattleModifiers — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers.gui.feature.modifiers_data_provider.GameplayImpact — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider._readClientDomain (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.getDomainModifiers (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.getDomains (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.getModifiers (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider — DECLARES_METHOD → battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider.isHiddenModifier (Runtime class dictionary)
- battle_modifiers.gui.feature.modifiers_data_provider.ModifiersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers.gui.feature.modifiers_data_provider.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:26Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 27 relationships.
