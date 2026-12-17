# grinch_common.cgf.freezing runtime API

- Module: grinch_common.cgf.freezing
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:55Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### grinch_common.cgf.freezing

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AwaitingFreezingComponent", 
    "CGF", 
    "ComponentProperty", 
    "GrinchFreezingConfigComponent", 
    "GrinchFreezingTriggerComponent", 
    "IAttacked", 
    "LOG_ERROR", 
    "Triggers", 
    "_AttackersData", 
    "absolute_import", 
    "registerComponent"
  ]
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "addAttacker", 
    "category", 
    "cleanup", 
    "domain", 
    "editorTitle", 
    "extractAttackers", 
    "getAttackersData", 
    "getCreationTime", 
    "getCurrentAttacker", 
    "hasAttackers", 
    "isValid", 
    "iterAttackersData", 
    "removeAttacker"
  ], 
  "bases": [
    "grinch_common.grinch_freezer.IAttacked"
  ]
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.addAttacker

- Kind: method
- Signature: (self, attackerId, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attackerId", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.cleanup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.extractAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.getAttackersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.getCreationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.getCurrentAttacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.hasAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.iterAttackersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.removeAttacker

- Kind: method
- Signature: (self, attackerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attackerId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.freezing.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.freezing.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.freezing.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.freezing.ComponentProperty"
}

### grinch_common.cgf.freezing.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.freezing.ComponentProperty"
}

### grinch_common.cgf.freezing.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.freezing.ComponentProperty"
}

### grinch_common.cgf.freezing.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.freezing.ComponentProperty"
}

### grinch_common.cgf.freezing.GrinchFreezingConfigComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "debuffDuration", 
    "domain", 
    "editorTitle", 
    "factorNames", 
    "factorOperations", 
    "factorValues", 
    "freezeDamage", 
    "freezingTime", 
    "getFactorFullData", 
    "ownerVehId", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.freezing.GrinchFreezingConfigComponent.getFactorFullData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.GrinchFreezingConfigComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/freezing.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.freezing.GrinchFreezingTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.freezing.IAttacked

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

### grinch_common.cgf.freezing.IAttacked.addAttacker

- Kind: method
- Signature: (self, attackerId, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.IAttacked", 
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

### grinch_common.cgf.freezing.IAttacked.getAttackersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.IAttacked", 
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

### grinch_common.cgf.freezing.IAttacked.getCurrentAttacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.IAttacked", 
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

### grinch_common.cgf.freezing.IAttacked.hasAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.IAttacked", 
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

### grinch_common.cgf.freezing.IAttacked.iterAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.IAttacked", 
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

### grinch_common.cgf.freezing.IAttacked.iterAttackersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.IAttacked", 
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

### grinch_common.cgf.freezing.IAttacked.removeAttacker

- Kind: method
- Signature: (self, attackerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.IAttacked", 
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

### grinch_common.cgf.freezing.LOG_ERROR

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
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_common.cgf.freezing._AttackersData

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

### grinch_common.cgf.freezing._AttackersData.addAttacker

- Kind: method
- Signature: (self, attackerId, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing._AttackersData", 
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

### grinch_common.cgf.freezing._AttackersData.getCurrentAttacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing._AttackersData", 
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

### grinch_common.cgf.freezing._AttackersData.hasAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing._AttackersData", 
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

### grinch_common.cgf.freezing._AttackersData.iterAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing._AttackersData", 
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

### grinch_common.cgf.freezing._AttackersData.iterAttackersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing._AttackersData", 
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

### grinch_common.cgf.freezing._AttackersData.removeAttacker

- Kind: method
- Signature: (self, attackerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing._AttackersData", 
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

### grinch_common.cgf.freezing.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch_common.cgf.freezing.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.freezing.AwaitingFreezingComponent.addAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.freezing.AwaitingFreezingComponent.cleanup (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.freezing.AwaitingFreezingComponent.extractAttackers (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.freezing.AwaitingFreezingComponent.getAttackersData (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.freezing.AwaitingFreezingComponent.getCreationTime (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.freezing.AwaitingFreezingComponent.getCurrentAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.freezing.AwaitingFreezingComponent.hasAttackers (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.freezing.AwaitingFreezingComponent.isValid (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.freezing.AwaitingFreezingComponent.iterAttackersData (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent — DECLARES_METHOD → grinch_common.cgf.freezing.AwaitingFreezingComponent.removeAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing.AwaitingFreezingComponent — INHERITS → grinch_common.grinch_freezer.IAttacked (Runtime class __bases__)
- grinch_common.cgf.freezing.ComponentProperty — DECLARES_METHOD → grinch_common.cgf.freezing.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.freezing.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.freezing.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.freezing.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.freezing.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.freezing.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.freezing.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.freezing.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.freezing.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.freezing.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.freezing.GrinchFreezingConfigComponent — DECLARES_METHOD → grinch_common.cgf.freezing.GrinchFreezingConfigComponent.getFactorFullData (Runtime class dictionary)
- grinch_common.cgf.freezing.GrinchFreezingConfigComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.freezing.GrinchFreezingTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.freezing.IAttacked — DECLARES_METHOD → grinch_common.cgf.freezing.IAttacked.addAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing.IAttacked — DECLARES_METHOD → grinch_common.cgf.freezing.IAttacked.getAttackersData (Runtime class dictionary)
- grinch_common.cgf.freezing.IAttacked — DECLARES_METHOD → grinch_common.cgf.freezing.IAttacked.getCurrentAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing.IAttacked — DECLARES_METHOD → grinch_common.cgf.freezing.IAttacked.hasAttackers (Runtime class dictionary)
- grinch_common.cgf.freezing.IAttacked — DECLARES_METHOD → grinch_common.cgf.freezing.IAttacked.iterAttackers (Runtime class dictionary)
- grinch_common.cgf.freezing.IAttacked — DECLARES_METHOD → grinch_common.cgf.freezing.IAttacked.iterAttackersData (Runtime class dictionary)
- grinch_common.cgf.freezing.IAttacked — DECLARES_METHOD → grinch_common.cgf.freezing.IAttacked.removeAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing.IAttacked — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.freezing._AttackersData — DECLARES_METHOD → grinch_common.cgf.freezing._AttackersData.addAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing._AttackersData — DECLARES_METHOD → grinch_common.cgf.freezing._AttackersData.getCurrentAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing._AttackersData — DECLARES_METHOD → grinch_common.cgf.freezing._AttackersData.hasAttackers (Runtime class dictionary)
- grinch_common.cgf.freezing._AttackersData — DECLARES_METHOD → grinch_common.cgf.freezing._AttackersData.iterAttackers (Runtime class dictionary)
- grinch_common.cgf.freezing._AttackersData — DECLARES_METHOD → grinch_common.cgf.freezing._AttackersData.iterAttackersData (Runtime class dictionary)
- grinch_common.cgf.freezing._AttackersData — DECLARES_METHOD → grinch_common.cgf.freezing._AttackersData.removeAttacker (Runtime class dictionary)
- grinch_common.cgf.freezing._AttackersData — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.freezing — IMPORTS → CGF (Runtime module namespace reference)
- grinch_common.cgf.freezing — IMPORTS → Triggers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:55Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 37 relationships.
