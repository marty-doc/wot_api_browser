# holiday_ops_common.configs.battle_bonuses_config runtime API

- Module: holiday_ops_common.configs.battle_bonuses_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:58Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### holiday_ops_common.configs.battle_bonuses_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleBonusApplier", 
    "BattleBonusesConfig", 
    "BattleBonusesConsts", 
    "Callable", 
    "Dict", 
    "List", 
    "MAX_ATMOSPHERE_LVL", 
    "MAX_VEHICLE_LEVEL", 
    "Optional", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "viewitems"
  ]
}

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleBonusApplier__getBonusData", 
    "_BattleBonusApplier__mergeBonusData", 
    "getBonusStatus", 
    "getDependenciesCount", 
    "mergeBonusData", 
    "mergeBonusDataForToken"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier._BattleBonusApplier__getBonusData

- Kind: method
- Signature: (cls, bonusType, choiceID, battleBonusesConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonusType", 
      "choiceID", 
      "battleBonusesConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier._BattleBonusApplier__mergeBonusData

- Kind: method
- Signature: (bonusData, bonuses, counts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonusData", 
      "bonuses", 
      "counts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.getBonusStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "bonusType", 
      "vehType", 
      "maxReachedLevel", 
      "isRented"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.getDependenciesCount

- Kind: method
- Signature: (battleBonusesConfig, inventoryCounter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "battleBonusesConfig", 
      "inventoryCounter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.mergeBonusData

- Kind: method
- Signature: (cls, bonusData, bonusType, choiceID, battleBonusesConfig, counts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "bonusData", 
      "bonusType", 
      "choiceID", 
      "battleBonusesConfig", 
      "counts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.mergeBonusDataForToken

- Kind: method
- Signature: (cls, bonusData, bonusType, choiceID, battleBonusesConfig, tokenID, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "cls", 
      "bonusData", 
      "bonusType", 
      "choiceID", 
      "battleBonusesConfig", 
      "tokenID", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_config", 
    "getBonusesByType", 
    "getBonusesChoiceByType", 
    "getCurrencyBonuses", 
    "getDependencies", 
    "getXPBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getBonusesByType

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getBonusesChoiceByType

- Kind: method
- Signature: (self, bonusType, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusType", 
      "choiceID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getCurrencyBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getDependencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getXPBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/battle_bonuses_config.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ALL_BONUSES_TYPES", 
    "APPLICABLE", 
    "BATTLE_BONUSES", 
    "BONUSES_SECTION", 
    "CHOOSABLE_BONUS_ID", 
    "CHOOSABLE_BONUS_NAME", 
    "CONFIG_NAME", 
    "CURRENCY_BONUSES", 
    "DEPENDENCIES", 
    "HO_CREDITS_FACTOR", 
    "HO_FREE_XP_FACTOR", 
    "HO_TANKMEN_XP_FACTOR", 
    "HO_XP_FACTOR", 
    "LEVEL_ERROR", 
    "VEHICLE_ERROR", 
    "XP_BONUSES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.battle_bonuses_config.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.battle_bonuses_config.Dict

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
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### holiday_ops_common.configs.battle_bonuses_config.List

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

### holiday_ops_common.configs.battle_bonuses_config.MAX_ATMOSPHERE_LVL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.configs.battle_bonuses_config.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.configs.battle_bonuses_config.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### holiday_ops_common.configs.battle_bonuses_config.viewitems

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

- holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier — DECLARES_METHOD → holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier._BattleBonusApplier__getBonusData (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier — DECLARES_METHOD → holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier._BattleBonusApplier__mergeBonusData (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier — DECLARES_METHOD → holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.getBonusStatus (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier — DECLARES_METHOD → holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.getDependenciesCount (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier — DECLARES_METHOD → holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.mergeBonusData (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier — DECLARES_METHOD → holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier.mergeBonusDataForToken (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusApplier — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig — DECLARES_METHOD → holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getBonusesByType (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig — DECLARES_METHOD → holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getBonusesChoiceByType (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig — DECLARES_METHOD → holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getCurrencyBonuses (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig — DECLARES_METHOD → holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getDependencies (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig — DECLARES_METHOD → holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig.getXPBonuses (Runtime class dictionary)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.BattleBonusesConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.List — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops_common.configs.battle_bonuses_config.List — INHERITS → typing.MutableSequence (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:58Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 20 relationships.
