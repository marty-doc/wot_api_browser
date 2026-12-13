# grinch_common.cgf.freezing runtime API

- Module: grinch_common.cgf.freezing
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:48Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### grinch_common.cgf.freezing

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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
  "attribute_count": 18, 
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
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.cleanup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.extractAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.getAttackersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.getCreationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.getCurrentAttacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.hasAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.iterAttackersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

### grinch_common.cgf.freezing.AwaitingFreezingComponent.removeAttacker

- Kind: method
- Signature: (self, attackerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.AwaitingFreezingComponent"
}

### grinch_common.cgf.freezing.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "owner_class": "grinch_common.cgf.freezing.ComponentProperty"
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
  "attribute_count": 18, 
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
  "owner_class": "grinch_common.cgf.freezing.GrinchFreezingConfigComponent"
}

### grinch_common.cgf.freezing.GrinchFreezingTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "attribute_count": 11, 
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
  "owner_class": "grinch_common.cgf.freezing.IAttacked"
}

### grinch_common.cgf.freezing.IAttacked.getAttackersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.IAttacked"
}

### grinch_common.cgf.freezing.IAttacked.getCurrentAttacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.IAttacked"
}

### grinch_common.cgf.freezing.IAttacked.hasAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.IAttacked"
}

### grinch_common.cgf.freezing.IAttacked.iterAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.IAttacked"
}

### grinch_common.cgf.freezing.IAttacked.iterAttackersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.IAttacked"
}

### grinch_common.cgf.freezing.IAttacked.removeAttacker

- Kind: method
- Signature: (self, attackerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing.IAttacked"
}

### grinch_common.cgf.freezing.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_common.cgf.freezing._AttackersData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "grinch_common.cgf.freezing._AttackersData"
}

### grinch_common.cgf.freezing._AttackersData.getCurrentAttacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing._AttackersData"
}

### grinch_common.cgf.freezing._AttackersData.hasAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing._AttackersData"
}

### grinch_common.cgf.freezing._AttackersData.iterAttackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing._AttackersData"
}

### grinch_common.cgf.freezing._AttackersData.iterAttackersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing._AttackersData"
}

### grinch_common.cgf.freezing._AttackersData.removeAttacker

- Kind: method
- Signature: (self, attackerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.freezing._AttackersData"
}

### grinch_common.cgf.freezing.registerComponent

- Kind: function
- Signature: (cls)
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

- 2026-12-12T22:42:16Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 37 relationships.
