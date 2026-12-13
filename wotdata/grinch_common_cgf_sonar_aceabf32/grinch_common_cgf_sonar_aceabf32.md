# grinch_common.cgf.sonar runtime API

- Module: grinch_common.cgf.sonar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:17Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### grinch_common.cgf.sonar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "GrinchChainedActivationComponent", 
    "GrinchChainedActivationControllerComponent", 
    "GrinchSonarComponent", 
    "GrinchSonarTriggerComponent", 
    "Triggers", 
    "absolute_import", 
    "registerComponent"
  ]
}

### grinch_common.cgf.sonar.ComponentProperty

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

### grinch_common.cgf.sonar.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.sonar.ComponentProperty"
}

### grinch_common.cgf.sonar.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.sonar.ComponentProperty"
}

### grinch_common.cgf.sonar.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.sonar.ComponentProperty"
}

### grinch_common.cgf.sonar.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.sonar.ComponentProperty"
}

### grinch_common.cgf.sonar.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.sonar.ComponentProperty"
}

### grinch_common.cgf.sonar.GrinchChainedActivationComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "order"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.sonar.GrinchChainedActivationControllerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "duration", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.sonar.GrinchSonarComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.sonar.GrinchSonarTriggerComponent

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

### grinch_common.cgf.sonar.registerComponent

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

- grinch_common.cgf.sonar.ComponentProperty — DECLARES_METHOD → grinch_common.cgf.sonar.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.sonar.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.sonar.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.sonar.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.sonar.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.sonar.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.sonar.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.sonar.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.sonar.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.sonar.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.sonar.GrinchChainedActivationComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.sonar.GrinchChainedActivationControllerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.sonar.GrinchSonarComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.sonar.GrinchSonarTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.sonar — IMPORTS → CGF (Runtime module namespace reference)
- grinch_common.cgf.sonar — IMPORTS → Triggers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:17Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 12 relationships.
