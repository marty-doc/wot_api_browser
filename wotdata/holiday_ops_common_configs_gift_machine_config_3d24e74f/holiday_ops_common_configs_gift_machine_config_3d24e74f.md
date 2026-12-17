# holiday_ops_common.configs.gift_machine_config runtime API

- Module: holiday_ops_common.configs.gift_machine_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:00Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### holiday_ops_common.configs.gift_machine_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Callable", 
    "Dict", 
    "GiftMachineConfig", 
    "GiftMachineConsts", 
    "Optional", 
    "absolute_import", 
    "viewitems"
  ]
}

### holiday_ops_common.configs.gift_machine_config.Callable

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

### holiday_ops_common.configs.gift_machine_config.Dict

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

### holiday_ops_common.configs.gift_machine_config.GiftMachineConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_config", 
    "checkDependencies", 
    "getCoinID", 
    "getCoinPrice", 
    "getCoinType", 
    "getDependencies"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.checkDependencies

- Kind: method
- Signature: (self, currencyLevel, tokensCountGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.gift_machine_config.GiftMachineConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currencyLevel", 
      "tokensCountGetter"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/gift_machine_config.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getCoinID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.gift_machine_config.GiftMachineConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/gift_machine_config.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getCoinPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.gift_machine_config.GiftMachineConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/gift_machine_config.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getCoinType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.gift_machine_config.GiftMachineConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/gift_machine_config.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getDependencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.gift_machine_config.GiftMachineConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/gift_machine_config.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.gift_machine_config.GiftMachineConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CONFIG_NAME", 
    "GIFT_MACHINE_COIN_ID", 
    "GIFT_MACHINE_COIN_PRICE", 
    "GIFT_MACHINE_COIN_TYPE", 
    "GIFT_MACHINE_DEPENDENCIES", 
    "LEVEL_DEPENDENCY", 
    "TOKENS_DEPENDENCY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.gift_machine_config.viewitems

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

- holiday_ops_common.configs.gift_machine_config.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.gift_machine_config.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- holiday_ops_common.configs.gift_machine_config.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.configs.gift_machine_config.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.configs.gift_machine_config.GiftMachineConfig — DECLARES_METHOD → holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.checkDependencies (Runtime class dictionary)
- holiday_ops_common.configs.gift_machine_config.GiftMachineConfig — DECLARES_METHOD → holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getCoinID (Runtime class dictionary)
- holiday_ops_common.configs.gift_machine_config.GiftMachineConfig — DECLARES_METHOD → holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getCoinPrice (Runtime class dictionary)
- holiday_ops_common.configs.gift_machine_config.GiftMachineConfig — DECLARES_METHOD → holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getCoinType (Runtime class dictionary)
- holiday_ops_common.configs.gift_machine_config.GiftMachineConfig — DECLARES_METHOD → holiday_ops_common.configs.gift_machine_config.GiftMachineConfig.getDependencies (Runtime class dictionary)
- holiday_ops_common.configs.gift_machine_config.GiftMachineConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.gift_machine_config.GiftMachineConsts — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:00Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
