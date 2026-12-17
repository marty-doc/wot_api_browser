# grinch_common.grinch_freezer runtime API

- Module: grinch_common.grinch_freezer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:59Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### grinch_common.grinch_freezer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "EXPIRABLE_FREEZER_COMPONENT_NAME", 
    "FREEZER_COMPONENT_NAME", 
    "FREEZER_DAMAGE_TRACKER_COMPONENT_NAME", 
    "FREEZER_DEBUF_COMPONENT_NAME", 
    "FREEZER_KILL_TRACKER_COMPONENT_NAME", 
    "FREEZER_LOCK_ABILITIES_COMPONENT_NAME", 
    "IAttacked", 
    "_AttackersData", 
    "_FreezingConfig", 
    "absolute_import", 
    "namedtuple"
  ]
}

### grinch_common.grinch_freezer.EXPIRABLE_FREEZER_COMPONENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_freezer.FREEZER_COMPONENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_freezer.FREEZER_DAMAGE_TRACKER_COMPONENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_freezer.FREEZER_DEBUF_COMPONENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_freezer.FREEZER_KILL_TRACKER_COMPONENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_freezer.FREEZER_LOCK_ABILITIES_COMPONENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_freezer.IAttacked

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addAttacker", 
    "getAttackersData", 
    "getCurrentAttacker", 
    "hasAttackers", 
    "iterAttackers", 
    "iterAttackersData", 
    "removeAttacker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.grinch_freezer.IAttacked.addAttacker

- Kind: method
- Signature: (self, attackerId, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer.IAttacked", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attackerId", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/grinch_freezer.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_freezer.IAttacked.getAttackersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer.IAttacked", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/grinch_freezer.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_freezer.IAttacked.getCurrentAttacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer.IAttacked", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/grinch_freezer.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_freezer.IAttacked.hasAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer.IAttacked", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/grinch_freezer.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_freezer.IAttacked.iterAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer.IAttacked", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/grinch_freezer.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_freezer.IAttacked.iterAttackersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer.IAttacked", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/grinch_freezer.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_freezer.IAttacked.removeAttacker

- Kind: method
- Signature: (self, attackerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer.IAttacked", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attackerId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/grinch_freezer.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_freezer._AttackersData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_AttackersData__attackers", 
    "_AttackersData__data", 
    "addAttacker", 
    "getCurrentAttacker", 
    "hasAttackers", 
    "iterAttackers", 
    "iterAttackersData", 
    "removeAttacker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.grinch_freezer._AttackersData.addAttacker

- Kind: method
- Signature: (self, attackerId, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer._AttackersData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attackerId", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/grinch_freezer.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_freezer._AttackersData.getCurrentAttacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer._AttackersData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/grinch_freezer.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_freezer._AttackersData.hasAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer._AttackersData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/grinch_freezer.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_freezer._AttackersData.iterAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer._AttackersData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/grinch_freezer.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_freezer._AttackersData.iterAttackersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer._AttackersData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/grinch_freezer.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_freezer._AttackersData.removeAttacker

- Kind: method
- Signature: (self, attackerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer._AttackersData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attackerId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/grinch_freezer.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_freezer._FreezingConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_FreezingConfig(freezingTime, freezeDuration, freezeDamage, debuffFactors, team)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "debuffFactors", 
    "freezeDamage", 
    "freezeDuration", 
    "freezingTime", 
    "team"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### grinch_common.grinch_freezer._FreezingConfig._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_freezer._FreezingConfig._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _FreezingConfig object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.grinch_freezer._FreezingConfig._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _FreezingConfig object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### grinch_common.grinch_freezer._FreezingConfig.debuffFactors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig"
}

### grinch_common.grinch_freezer._FreezingConfig.freezeDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig"
}

### grinch_common.grinch_freezer._FreezingConfig.freezeDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig"
}

### grinch_common.grinch_freezer._FreezingConfig.freezingTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig"
}

### grinch_common.grinch_freezer._FreezingConfig.team

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_freezer._FreezingConfig"
}

### grinch_common.grinch_freezer.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch_common.grinch_freezer.IAttacked — DECLARES_METHOD → grinch_common.grinch_freezer.IAttacked.addAttacker (Runtime class dictionary)
- grinch_common.grinch_freezer.IAttacked — DECLARES_METHOD → grinch_common.grinch_freezer.IAttacked.getAttackersData (Runtime class dictionary)
- grinch_common.grinch_freezer.IAttacked — DECLARES_METHOD → grinch_common.grinch_freezer.IAttacked.getCurrentAttacker (Runtime class dictionary)
- grinch_common.grinch_freezer.IAttacked — DECLARES_METHOD → grinch_common.grinch_freezer.IAttacked.hasAttackers (Runtime class dictionary)
- grinch_common.grinch_freezer.IAttacked — DECLARES_METHOD → grinch_common.grinch_freezer.IAttacked.iterAttackers (Runtime class dictionary)
- grinch_common.grinch_freezer.IAttacked — DECLARES_METHOD → grinch_common.grinch_freezer.IAttacked.iterAttackersData (Runtime class dictionary)
- grinch_common.grinch_freezer.IAttacked — DECLARES_METHOD → grinch_common.grinch_freezer.IAttacked.removeAttacker (Runtime class dictionary)
- grinch_common.grinch_freezer.IAttacked — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_freezer._AttackersData — DECLARES_METHOD → grinch_common.grinch_freezer._AttackersData.addAttacker (Runtime class dictionary)
- grinch_common.grinch_freezer._AttackersData — DECLARES_METHOD → grinch_common.grinch_freezer._AttackersData.getCurrentAttacker (Runtime class dictionary)
- grinch_common.grinch_freezer._AttackersData — DECLARES_METHOD → grinch_common.grinch_freezer._AttackersData.hasAttackers (Runtime class dictionary)
- grinch_common.grinch_freezer._AttackersData — DECLARES_METHOD → grinch_common.grinch_freezer._AttackersData.iterAttackers (Runtime class dictionary)
- grinch_common.grinch_freezer._AttackersData — DECLARES_METHOD → grinch_common.grinch_freezer._AttackersData.iterAttackersData (Runtime class dictionary)
- grinch_common.grinch_freezer._AttackersData — DECLARES_METHOD → grinch_common.grinch_freezer._AttackersData.removeAttacker (Runtime class dictionary)
- grinch_common.grinch_freezer._AttackersData — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_freezer._FreezingConfig — DECLARES_METHOD → grinch_common.grinch_freezer._FreezingConfig._asdict (Runtime class dictionary)
- grinch_common.grinch_freezer._FreezingConfig — DECLARES_METHOD → grinch_common.grinch_freezer._FreezingConfig._make (Runtime class dictionary)
- grinch_common.grinch_freezer._FreezingConfig — DECLARES_METHOD → grinch_common.grinch_freezer._FreezingConfig._replace (Runtime class dictionary)
- grinch_common.grinch_freezer._FreezingConfig — DECLARES_PROPERTY → grinch_common.grinch_freezer._FreezingConfig.debuffFactors (Runtime property descriptor)
- grinch_common.grinch_freezer._FreezingConfig — DECLARES_PROPERTY → grinch_common.grinch_freezer._FreezingConfig.freezeDamage (Runtime property descriptor)
- grinch_common.grinch_freezer._FreezingConfig — DECLARES_PROPERTY → grinch_common.grinch_freezer._FreezingConfig.freezeDuration (Runtime property descriptor)
- grinch_common.grinch_freezer._FreezingConfig — DECLARES_PROPERTY → grinch_common.grinch_freezer._FreezingConfig.freezingTime (Runtime property descriptor)
- grinch_common.grinch_freezer._FreezingConfig — DECLARES_PROPERTY → grinch_common.grinch_freezer._FreezingConfig.team (Runtime property descriptor)
- grinch_common.grinch_freezer._FreezingConfig — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:59Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 24 relationships.
