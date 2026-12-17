# cgf_demo.test_replicable runtime API

- Module: cgf_demo.test_replicable
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:08Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### cgf_demo.test_replicable

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "DEMO_CATEGORY", 
    "Math", 
    "TestReplicableComponentDescriptor", 
    "absolute_import"
  ]
}

### cgf_demo.test_replicable.ComponentProperty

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

### cgf_demo.test_replicable.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_demo.test_replicable.ComponentProperty", 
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

### cgf_demo.test_replicable.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_demo.test_replicable.ComponentProperty"
}

### cgf_demo.test_replicable.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_demo.test_replicable.ComponentProperty"
}

### cgf_demo.test_replicable.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_demo.test_replicable.ComponentProperty"
}

### cgf_demo.test_replicable.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_demo.test_replicable.ComponentProperty"
}

### cgf_demo.test_replicable.DEMO_CATEGORY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### cgf_demo.test_replicable.TestReplicableComponentDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "assetIndex", 
    "assets", 
    "category", 
    "editorTitle", 
    "replicableFloat", 
    "replicableInt", 
    "replicableString", 
    "replicableStringList", 
    "replicableVector3"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_demo.test_replicable.ComponentProperty — DECLARES_METHOD → cgf_demo.test_replicable.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_demo.test_replicable.ComponentProperty — DECLARES_PROPERTY → cgf_demo.test_replicable.ComponentProperty.index (Runtime property descriptor)
- cgf_demo.test_replicable.ComponentProperty — DECLARES_PROPERTY → cgf_demo.test_replicable.ComponentProperty.metadata (Runtime property descriptor)
- cgf_demo.test_replicable.ComponentProperty — DECLARES_PROPERTY → cgf_demo.test_replicable.ComponentProperty.name (Runtime property descriptor)
- cgf_demo.test_replicable.ComponentProperty — DECLARES_PROPERTY → cgf_demo.test_replicable.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_demo.test_replicable.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_demo.test_replicable.TestReplicableComponentDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_demo.test_replicable — IMPORTS → CGF (Runtime module namespace reference)
- cgf_demo.test_replicable — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:08Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.
