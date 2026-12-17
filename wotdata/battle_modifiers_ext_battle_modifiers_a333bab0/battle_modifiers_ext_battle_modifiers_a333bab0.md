# battle_modifiers_ext.battle_modifiers runtime API

- Module: battle_modifiers_ext.battle_modifiers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:38Z
- Symbols: 206
- Resources: 0

## Runtime symbols

### battle_modifiers_ext.battle_modifiers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "Any", 
    "BATTLE_MODIFIERS_DIR", 
    "BATTLE_MODIFIERS_XML", 
    "BaseBattleParam", 
    "BattleModifier", 
    "BattleModifiers", 
    "BattleParam", 
    "BattleParams", 
    "DataSection", 
    "FAKE_PARAM_NAME", 
    "FakeBattleModifier", 
    "FakeBattleParam", 
    "GameplayImpact", 
    "IS_DEVELOPMENT", 
    "LOG_DEBUG_DEV", 
    "LOG_WARNING", 
    "List", 
    "ModificationTree", 
    "ModifierBase", 
    "ModifierDomain", 
    "ModifierRestriction", 
    "ModifierScope", 
    "NodeType", 
    "Optional", 
    "OrderedDict", 
    "ResMgr", 
    "Serializable", 
    "SoftException", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Union", 
    "UseType", 
    "VSEBattleModifier", 
    "_readModifiersSection", 
    "absolute_import", 
    "battle_modifiers", 
    "battle_params", 
    "constants_modifications", 
    "g_cache", 
    "getDevGlobalModifiers", 
    "iteritems", 
    "itervalues", 
    "lfilter", 
    "listvalues", 
    "modifier_appliers", 
    "modifier_readers", 
    "readGlobalBattleModifiers", 
    "vehicle_modifications", 
    "viewvalues"
  ]
}

### battle_modifiers_ext.battle_modifiers.BATTLE_MODIFIERS_DIR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_modifiers_ext.battle_modifiers.BATTLE_MODIFIERS_XML

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_modifiers_ext.battle_modifiers.BaseBattleParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clientData", 
    "domain", 
    "id", 
    "isHashable", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable"
  ]
}

### battle_modifiers_ext.battle_modifiers.BaseBattleParam.isHashable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BaseBattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.BattleModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleModifier__modificationTree", 
    "_configureParam", 
    "_initFromConfig", 
    "_initFromDescr", 
    "_makeDescr", 
    "_makeId", 
    "hasUniqueID"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifiers.ModifierBase"
  ]
}

### battle_modifiers_ext.battle_modifiers.BattleModifier._configureParam

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.BattleModifier._initFromConfig

- Kind: method
- Signature: (self, config, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.BattleModifier._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.BattleModifier._makeDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.BattleModifier._makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.BattleModifier.hasUniqueID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.BattleModifiers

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

### battle_modifiers_ext.battle_modifiers.BattleModifiers._BattleModifiers__makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers._initFromConfig

- Kind: method
- Signature: (self, config, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers.clearConstantsModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers.clearVehicleModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers.descr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers.domain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers.get

- Kind: method
- Signature: (self, paramId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers.getConstantsModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers.getConstantsOriginal

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers.getVehicleModification

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers.getVsePlansByAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers.haveDomain

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers.haveScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers.retrieveDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleModifiers.scope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers", 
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

### battle_modifiers_ext.battle_modifiers.BattleParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initFromConfig", 
    "dataType", 
    "isHashable", 
    "maxValue", 
    "minValue", 
    "readClientData", 
    "readDataType", 
    "readDomain", 
    "readId", 
    "readScope", 
    "validators"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_params.BaseBattleParam"
  ]
}

### battle_modifiers_ext.battle_modifiers.BattleParam._initFromConfig

- Kind: method
- Signature: (self, config, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleParam", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.BattleParam.isHashable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.BattleParam.readClientData

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.BattleParam.readDataType

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.BattleParam.readDomain

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.BattleParam.readId

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.BattleParam.readScope

- Kind: method
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.BattleParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 110, 
  "attribute_names": [
    "AIMING_TIME", 
    "ALL", 
    "AMMO_BAY_HEALTH", 
    "ARMOR_DAMAGE_FIRST", 
    "ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_FIRST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_CONE_ANGLE", 
    "ARMOR_SPALLS_DAMAGE_ABSORPTION", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_FIRST", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_LAST", 
    "ARMOR_SPALLS_IMPACT_RADIUS", 
    "AUTORELOAD_TIME", 
    "AUTO_SHOOT_DISPERSION_PER_SHOT", 
    "AUTO_SHOOT_MAX_SHOT_DISPERSION_FACTOR", 
    "BATTLE_LENGTH", 
    "BK_MAX_SPEED", 
    "BONUS_CAPS_OVERRIDES", 
    "BURST_INTERVAL", 
    "CALIBER_TO_EXPLOSION_RADIUS", 
    "CHANGE_SHELL_TYPE", 
    "CHASSIS_DECALS", 
    "CHASSIS_HEALTH", 
    "CLIP_INTERVAL", 
    "CRYSTAL_REWARDS", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DAMAGE_RANDOMIZATION", 
    "DAMAGE_RANDOMIZATION_TYPE", 
    "DESTRUCTION_EFFECT", 
    "DEVICE_DAMAGE_FIRST", 
    "DEVICE_DAMAGE_LAST", 
    "DIRT_RELEASE_RATE", 
    "DISP_FACTOR_AFTER_SHOT", 
    "DISP_FACTOR_CHASSIS_MOVEMENT", 
    "DISP_FACTOR_CHASSIS_ROTATION", 
    "DISP_FACTOR_TURRET_ROTATION", 
    "DISP_FACTOR_WHILE_GUN_DAMAGED", 
    "DIVING_DESTRUCTION_DELAY", 
    "DYNAMIC", 
    "ENGINE_FIRE_FACTOR", 
    "ENGINE_HEALTH", 
    "ENGINE_POWER", 
    "ENGINE_SOUNDS", 
    "ENV_CHASSIS_DAMAGE", 
    "ENV_HULL_DAMAGE", 
    "ENV_MODULE_DAMAGE_CHANCE", 
    "ENV_TANKMAN_DAMAGE_CHANCE", 
    "EQUIPMENT_COOLDOWN", 
    "EXHAUST_EFFECTS", 
    "FAKE_MODIFIER", 
    "FORCED_RELOAD_TIME", 
    "FUEL_TANK_HEALTH", 
    "FULL_DESTRUCTION_EFFECT", 
    "FWD_FRICTION", 
    "FW_MAX_SPEED", 
    "GOLD_RESERVE_GAINS", 
    "GRAVITY_FACTOR", 
    "GUN_EFFECTS", 
    "GUN_HEALTH", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "GUN_ROTATION_SPEED", 
    "INVISIBILITY_FACTOR_AT_SHOT", 
    "INVISIBILITY_ON_MOVE", 
    "INVISIBILITY_ON_STILL", 
    "MAX_DIRT", 
    "MODE_CREDITS_FACTOR", 
    "NORMALIZATION_ANGLE", 
    "PIERCING_POWER_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "PIERCING_POWER_LAST", 
    "PIERCING_POWER_RANDOMIZATION", 
    "PIERCING_POWER_RANDOMIZATION_TYPE", 
    "POSTMORTEM_OVERRIDES", 
    "RADIO_DISTANCE", 
    "RELOAD_TIME", 
    "REPAIR_SPEED", 
    "RICOCHET_ANGLE", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "ROTATION_SPEED_ON_MOVE", 
    "ROTATION_SPEED_ON_STILL", 
    "SHELL_GRAVITY", 
    "SHELL_SPEED", 
    "SHELL_STUN", 
    "SHOT_DISPERSION_RADIUS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SIDE_FRICTION", 
    "SOUND_NOTIFICATIONS", 
    "STUN_FACTOR_ENGINE_POWER", 
    "STUN_FACTOR_MAX_SPEED", 
    "STUN_FACTOR_TURRET_TRAVERSE", 
    "STUN_FACTOR_VEHICLE_ROTATION_SPEED", 
    "SURVEYING_DEVICE_HEALTH", 
    "TURRET_PRESSURE_DAMAGE", 
    "TURRET_RAMMING_DAMAGE", 
    "TURRET_ROTATION_SPEED", 
    "TURRET_ROTATOR_HEALTH", 
    "TWIN_GUN_RELOAD_TIME", 
    "VEHICLE_AOI_RADIUS", 
    "VEHICLE_HEALTH", 
    "VEHICLE_PRESSURE_DAMAGE", 
    "VEHICLE_RAMMING_DAMAGE", 
    "VISION_MAX_RADIUS", 
    "VISION_MIN_RADIUS", 
    "VISION_RADIUS", 
    "VISION_TIME", 
    "VSE_MODIFIER"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### battle_modifiers_ext.battle_modifiers.DataSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "asBinary", 
    "asBlob", 
    "asBool", 
    "asFloat", 
    "asInt", 
    "asInt64", 
    "asMatrix", 
    "asString", 
    "asVector2", 
    "asVector3", 
    "asVector4", 
    "asWideString", 
    "child", 
    "childName", 
    "cleanName", 
    "copy", 
    "copyToZip", 
    "createSection", 
    "createSectionFromString", 
    "deleteSection", 
    "getFirstIndex", 
    "has_key", 
    "insertSection", 
    "isAttribute", 
    "isNameClean", 
    "items", 
    "keys", 
    "name", 
    "parentSection", 
    "readBlob", 
    "readBool", 
    "readFloat", 
    "readFloats", 
    "readInt", 
    "readInt64", 
    "readInts", 
    "readMatrix", 
    "readString", 
    "readStrings", 
    "readVector2", 
    "readVector2s", 
    "readVector3", 
    "readVector3s", 
    "readVector4", 
    "readVector4s", 
    "readWideString", 
    "readWideStrings", 
    "references", 
    "rootSection", 
    "save", 
    "values", 
    "write", 
    "writeBlob", 
    "writeBool", 
    "writeFloat", 
    "writeFloats", 
    "writeInt", 
    "writeInt64", 
    "writeInts", 
    "writeMatrix", 
    "writeString", 
    "writeStrings", 
    "writeVector2", 
    "writeVector2s", 
    "writeVector3", 
    "writeVector3s", 
    "writeVector4", 
    "writeWideString", 
    "writeWideStrings", 
    "writewriteVector4sBlob"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### battle_modifiers_ext.battle_modifiers.DataSection.asBinary

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

### battle_modifiers_ext.battle_modifiers.DataSection.asBlob

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

### battle_modifiers_ext.battle_modifiers.DataSection.asBool

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

### battle_modifiers_ext.battle_modifiers.DataSection.asFloat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

### battle_modifiers_ext.battle_modifiers.DataSection.asInt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

### battle_modifiers_ext.battle_modifiers.DataSection.asInt64

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

### battle_modifiers_ext.battle_modifiers.DataSection.asMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

### battle_modifiers_ext.battle_modifiers.DataSection.asString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

### battle_modifiers_ext.battle_modifiers.DataSection.asVector2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

### battle_modifiers_ext.battle_modifiers.DataSection.asVector3

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

### battle_modifiers_ext.battle_modifiers.DataSection.asVector4

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

### battle_modifiers_ext.battle_modifiers.DataSection.asWideString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

### battle_modifiers_ext.battle_modifiers.DataSection.child

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

child(self: ResMgr.DataSection, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "child(self: ResMgr.DataSection, arg0: int) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.childName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

childName(self: ResMgr.DataSection, arg0: int) -> unicode


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "childName(self: ResMgr.DataSection, arg0: int) -> unicode\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.cleanName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cleanName(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cleanName(self: ResMgr.DataSection) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.copy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.copyToZip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copyToZip(self: ResMgr.DataSection) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "copyToZip(self: ResMgr.DataSection) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.createSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSection(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createSection(self: ResMgr.DataSection, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.createSectionFromString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.deleteSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.getFirstIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.has_key

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

has_key(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "has_key(self: ResMgr.DataSection, arg0: unicode) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.insertSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.isAttribute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

### battle_modifiers_ext.battle_modifiers.DataSection.isNameClean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isNameClean(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isNameClean(self: ResMgr.DataSection) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "items(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keys(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "keys(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

### battle_modifiers_ext.battle_modifiers.DataSection.parentSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readVector4s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.readWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.references

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

### battle_modifiers_ext.battle_modifiers.DataSection.rootSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

save(self: ResMgr.DataSection, path: unicode = u'') -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "save(self: ResMgr.DataSection, path: unicode = u'') -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.values

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

values(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "values(self: ResMgr.DataSection) -> list\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writeWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.DataSection.writewriteVector4sBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None


Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None\n", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.FAKE_PARAM_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_FakeBattleModifier__readRestrictions", 
    "_FakeBattleModifier__readUseType", 
    "_FakeBattleModifier__readValue", 
    "_configureParam", 
    "_initFromConfig", 
    "_initFromDescr", 
    "_makeDescr", 
    "_makeId"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifiers.ModifierBase"
  ]
}

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._FakeBattleModifier__readRestrictions

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._FakeBattleModifier__readUseType

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._FakeBattleModifier__readValue

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._configureParam

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._initFromConfig

- Kind: method
- Signature: (self, config, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._makeDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.FakeBattleParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_FakeBattleParam__descr", 
    "_FakeBattleParam__initialize", 
    "_FakeBattleParam__makeDescr", 
    "_initFromConfig", 
    "_initFromDescr", 
    "descr"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_params.BaseBattleParam"
  ]
}

### battle_modifiers_ext.battle_modifiers.FakeBattleParam._FakeBattleParam__initialize

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleParam", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.FakeBattleParam._FakeBattleParam__makeDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.FakeBattleParam._initFromConfig

- Kind: method
- Signature: (self, config, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleParam", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.FakeBattleParam._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleParam", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.FakeBattleParam.descr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleParam", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.GameplayImpact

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

### battle_modifiers_ext.battle_modifiers.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.battle_modifiers.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_modifiers_ext.battle_modifiers.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_modifiers_ext.battle_modifiers.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### battle_modifiers_ext.battle_modifiers.ModificationTree

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_ModificationTree__descr", 
    "_ModificationTree__id", 
    "_ModificationTree__makeId", 
    "_ModificationTree__parseRootNode", 
    "_ModificationTree__parseShellNode", 
    "_ModificationTree__parseVehicleNode", 
    "_ModificationTree__readModificationNode", 
    "_ModificationTree__readNodes", 
    "_ModificationTree__readRootNode", 
    "_ModificationTree__readShellFilterKeys", 
    "_ModificationTree__readShellNode", 
    "_ModificationTree__readVehicleFilterKeys", 
    "_ModificationTree__readVehicleNode", 
    "_ModificationTree__retrieveModificationNode", 
    "_initFromConfig", 
    "_initFromDescr", 
    "descr", 
    "id", 
    "nodes", 
    "param"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable"
  ]
}

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__parseRootNode

- Kind: method
- Signature: (self, descr, accDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descr", 
      "accDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__parseShellNode

- Kind: method
- Signature: (self, descr, accDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descr", 
      "accDict"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__parseVehicleNode

- Kind: method
- Signature: (self, descr, accDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descr", 
      "accDict"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readModificationNode

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readNodes

- Kind: method
- Signature: (self, config, nodeType, accDict, accDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "config", 
      "nodeType", 
      "accDict", 
      "accDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readRootNode

- Kind: method
- Signature: (self, config, accDict, accDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "config", 
      "accDict", 
      "accDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readShellFilterKeys

- Kind: method
- Signature: (self, config, isImproved)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "isImproved"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readShellNode

- Kind: method
- Signature: (self, config, accDict, accDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "config", 
      "accDict", 
      "accDescr"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readVehicleFilterKeys

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readVehicleNode

- Kind: method
- Signature: (self, config, accDict, accDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "config", 
      "accDict", 
      "accDescr"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__retrieveModificationNode

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModificationTree._initFromConfig

- Kind: method
- Signature: (self, config, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModificationTree._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModificationTree.descr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModificationTree.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_filters.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModifierBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_configureGameplayImpact", 
    "_configureParam", 
    "_descr", 
    "_id", 
    "_initFromConfig", 
    "_makeDescr", 
    "_makeId", 
    "descr", 
    "gameplayImpact", 
    "hasUniqueID", 
    "id", 
    "maxValue", 
    "minValue", 
    "param", 
    "useType", 
    "value"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable"
  ]
}

### battle_modifiers_ext.battle_modifiers.ModifierBase._configureGameplayImpact

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModifierBase._configureParam

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModifierBase._initFromConfig

- Kind: method
- Signature: (self, config, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModifierBase._makeDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModifierBase._makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModifierBase.descr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModifierBase.hasUniqueID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModifierBase.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ModifierDomain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "COMMON", 
    "CONSTANTS", 
    "DEFAULT", 
    "ENGINE", 
    "FAKE", 
    "GUN", 
    "GUN_COMPONENTS", 
    "HULL", 
    "ID_TO_NAME", 
    "NAMES", 
    "NAME_TO_ID", 
    "PHYSICS", 
    "RADIO", 
    "SHELL", 
    "SHELL_COMPONENTS", 
    "SHELL_TYPE", 
    "SHOT", 
    "SHOT_COMPONENTS", 
    "TURRET", 
    "TURRET_COMPONENTS", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEH_TYPE", 
    "VEH_TYPE_COMPONENTS", 
    "VSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifiers.ModifierRestriction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ID_TO_NAME", 
    "LIMITS", 
    "MAX", 
    "MIN", 
    "NAMES", 
    "NAME_TO_ID", 
    "USE_TYPES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifiers.ModifierScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BASE", 
    "BATTLE", 
    "CELL", 
    "CLIENT", 
    "FULL", 
    "HANGAR", 
    "ID_TO_NAME", 
    "NAMES", 
    "NAME_TO_ID", 
    "POST_BATTLE"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### battle_modifiers_ext.battle_modifiers.NodeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ROOT", 
    "SHELL", 
    "SUPPORTED_DOMAINS", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifiers.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### battle_modifiers_ext.battle_modifiers.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_modifiers_ext.battle_modifiers.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifiers.ResMgr.addToCache

- Kind: method
- Signature: (ftPath, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ftPath", 
      "xml"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ResMgr.findFirstPathOccurrence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filePath", 
      "extensionsOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ResMgr.isInCache

- Kind: method
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ResMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ResMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "filepath", 
      "createIfMissing"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "resourceID", 
      "recurse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.Serializable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initFromConfig", 
    "_initFromDescr", 
    "descr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifiers.Serializable._initFromConfig

- Kind: method
- Signature: (self, source, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.Serializable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_helpers.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.Serializable._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.Serializable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_helpers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.Serializable.descr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.Serializable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_helpers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.SoftException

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

### battle_modifiers_ext.battle_modifiers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.battle_modifiers.Tuple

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

### battle_modifiers_ext.battle_modifiers.UseType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ADD", 
    "ALL", 
    "ALL_WITH_UNDEFINED", 
    "DIMENSIONAL_TYPES", 
    "ID_TO_NAME", 
    "MUL", 
    "NAMES", 
    "NAME_TO_ID", 
    "NON_DIMENSIONAL_TYPES", 
    "UNDEFINED", 
    "VAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.battle_modifiers.VSEBattleModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_configureGameplayImpact", 
    "_configureParam", 
    "_initFromConfig", 
    "_initFromDescr", 
    "_makeDescr", 
    "_makeId"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifiers.ModifierBase"
  ]
}

### battle_modifiers_ext.battle_modifiers.VSEBattleModifier._configureGameplayImpact

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.VSEBattleModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.VSEBattleModifier._configureParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.VSEBattleModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.VSEBattleModifier._initFromConfig

- Kind: method
- Signature: (self, config, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.VSEBattleModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.VSEBattleModifier._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.VSEBattleModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.VSEBattleModifier._makeDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.VSEBattleModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.VSEBattleModifier._makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.battle_modifiers.VSEBattleModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers._readModifiersSection

- Kind: function
- Signature: (battleModifiersXML=battle_modifiers.xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "battleModifiersXML"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "battle_modifiers.xml"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.g_cache

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### battle_modifiers_ext.battle_modifiers.getDevGlobalModifiers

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
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_modifiers_ext.battle_modifiers.itervalues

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
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_modifiers_ext.battle_modifiers.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "filter(function or None, iterable) -> list, string or tuple\n\nReturn a sequence yielding those items of iterable for which function(item)\nis true. If function is None, return the items that are true.\nIf iterable is a string or a tuple, the result also has that type; otherwise\nit is always a list.", 
    "kind": "native_callable"
  }
}

### battle_modifiers_ext.battle_modifiers.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.readGlobalBattleModifiers

- Kind: function
- Signature: (battleModifiersXML=battle_modifiers.xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "battleModifiersXML"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "battle_modifiers.xml"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.battle_modifiers.viewvalues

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

- battle_modifiers_ext.battle_modifiers.BaseBattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BaseBattleParam.isHashable (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BaseBattleParam — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers.domain (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers.get (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers.getConstantsModification (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers.getVehicleModification (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers.haveDomain (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers.haveScope (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers.id (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers.retrieveDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifiers.scope (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — INHERITS → battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.BattleModifiers — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.BattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifier._configureParam (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifier._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifier._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifier._makeDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifier._makeId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleModifier.hasUniqueID (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifier — INHERITS → battle_modifiers_ext.battle_modifiers.ModifierBase (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.BattleParams — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleParam._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleParam.isHashable (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleParam.readClientData (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleParam.readDataType (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleParam.readDomain (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleParam.readId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.BattleParam.readScope (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleParam — INHERITS → battle_modifiers_ext.battle_params.BaseBattleParam (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.child (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.childName (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.cleanName (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.copy (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.copyToZip (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.createSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.createSectionFromString (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.deleteSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.getFirstIndex (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.has_key (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.insertSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.isNameClean (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.items (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.keys (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.parentSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readBlob (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readBool (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readFloat (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readFloats (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readInt (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readInt64 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readInts (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readMatrix (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readString (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readStrings (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readVector2 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readVector2s (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readVector3 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readVector3s (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readVector4 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readVector4s (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readWideString (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.readWideStrings (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.rootSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.save (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.values (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.write (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeBlob (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeBool (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeFloat (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeFloats (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeInt (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeInt64 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeInts (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeMatrix (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeString (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeStrings (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeVector2 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeVector2s (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeVector3 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeVector3s (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeVector4 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeWideString (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writeWideStrings (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.DataSection.writewriteVector4sBlob (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifiers.DataSection.asBinary (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifiers.DataSection.asBlob (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifiers.DataSection.asBool (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifiers.DataSection.asFloat (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifiers.DataSection.asInt (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifiers.DataSection.asInt64 (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifiers.DataSection.asMatrix (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifiers.DataSection.asString (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifiers.DataSection.asVector2 (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifiers.DataSection.asVector3 (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifiers.DataSection.asVector4 (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifiers.DataSection.asWideString (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifiers.DataSection.isAttribute (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifiers.DataSection.name (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection — DECLARES_PROPERTY → battle_modifiers_ext.battle_modifiers.DataSection.references (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.FakeBattleModifier._FakeBattleModifier__readRestrictions (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.FakeBattleModifier._FakeBattleModifier__readUseType (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.FakeBattleModifier._FakeBattleModifier__readValue (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.FakeBattleModifier._configureParam (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.FakeBattleModifier._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.FakeBattleModifier._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.FakeBattleModifier._makeDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.FakeBattleModifier._makeId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier — INHERITS → battle_modifiers_ext.battle_modifiers.ModifierBase (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.FakeBattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.FakeBattleParam._FakeBattleParam__initialize (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.FakeBattleParam._FakeBattleParam__makeDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.FakeBattleParam._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.FakeBattleParam._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleParam — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.FakeBattleParam.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleParam — INHERITS → battle_modifiers_ext.battle_params.BaseBattleParam (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.GameplayImpact — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.List — INHERITS → __builtin__.list (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__makeId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__parseRootNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__parseShellNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__parseVehicleNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readModificationNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readNodes (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readRootNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readShellFilterKeys (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readShellNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readVehicleFilterKeys (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readVehicleNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__retrieveModificationNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModificationTree.id (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.ModifierBase — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModifierBase._configureGameplayImpact (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierBase — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModifierBase._configureParam (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierBase — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModifierBase._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierBase — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModifierBase._makeDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierBase — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModifierBase._makeId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierBase — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModifierBase.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierBase — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModifierBase.hasUniqueID (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierBase — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ModifierBase.id (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierBase — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.ModifierDomain — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.ModifierRestriction — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.ModifierScope — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.NodeType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.OrderedDict.clear (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.OrderedDict.copy (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.OrderedDict.fromkeys (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.OrderedDict.items (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.OrderedDict.iteritems (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.OrderedDict.iterkeys (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.OrderedDict.itervalues (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.OrderedDict.keys (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.OrderedDict.move_to_end (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.OrderedDict.pop (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.OrderedDict.popitem (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.OrderedDict.setdefault (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.OrderedDict.update (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.OrderedDict.values (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.ResMgr — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ResMgr.addToCache (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ResMgr — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ResMgr — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ResMgr.isInCache (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ResMgr — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ResMgr.openSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ResMgr — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.ResMgr.purge (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.Serializable — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.Serializable._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.Serializable — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.Serializable._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.Serializable — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.Serializable.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.Serializable — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.UseType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.VSEBattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.VSEBattleModifier._configureGameplayImpact (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.VSEBattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.VSEBattleModifier._configureParam (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.VSEBattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.VSEBattleModifier._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.VSEBattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.VSEBattleModifier._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.VSEBattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.VSEBattleModifier._makeDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.VSEBattleModifier — DECLARES_METHOD → battle_modifiers_ext.battle_modifiers.VSEBattleModifier._makeId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.VSEBattleModifier — INHERITS → battle_modifiers_ext.battle_modifiers.ModifierBase (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers — IMPORTS → battle_modifiers_common.battle_modifiers (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifiers — IMPORTS → battle_modifiers_ext.battle_modifier.modifier_appliers (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifiers — IMPORTS → battle_modifiers_ext.battle_modifier.modifier_readers (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifiers — IMPORTS → battle_modifiers_ext.battle_params (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifiers — IMPORTS → battle_modifiers_ext.modification_cache.constants_modifications (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifiers — IMPORTS → battle_modifiers_ext.modification_cache.vehicle_modifications (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:38Z | runtime_introspection | Read-only REPL inventory: 206 symbols and 198 relationships.
