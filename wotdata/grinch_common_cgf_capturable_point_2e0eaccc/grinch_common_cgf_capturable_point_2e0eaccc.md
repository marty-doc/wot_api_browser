# grinch_common.cgf.capturable_point runtime API

- Module: grinch_common.cgf.capturable_point
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:54Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### grinch_common.cgf.capturable_point

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "GrinchAnnouncementCooldownComponent", 
    "GrinchBaseTurretComponent", 
    "GrinchBaseTurretSpawnTarget", 
    "GrinchCapturablePointComponentDescr", 
    "GrinchDefenceTurretEmplacement", 
    "GrinchPointPenalty", 
    "Triggers", 
    "absolute_import", 
    "registerComponent"
  ]
}

### grinch_common.cgf.capturable_point.ComponentProperty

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

### grinch_common.cgf.capturable_point.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.capturable_point.ComponentProperty", 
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

### grinch_common.cgf.capturable_point.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.capturable_point.ComponentProperty"
}

### grinch_common.cgf.capturable_point.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.capturable_point.ComponentProperty"
}

### grinch_common.cgf.capturable_point.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.capturable_point.ComponentProperty"
}

### grinch_common.cgf.capturable_point.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.capturable_point.ComponentProperty"
}

### grinch_common.cgf.capturable_point.GrinchAnnouncementCooldownComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.capturable_point.GrinchBaseTurretComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "category", 
    "domain", 
    "editor", 
    "editorTitle", 
    "pointName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.capturable_point.GrinchBaseTurretSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editor", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.capturable_point.GrinchCapturablePointComponentDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "capturablePointName", 
    "category", 
    "domain", 
    "maxPoints", 
    "pointsForInvader", 
    "rollbackPoints", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.capturable_point.GrinchDefenceTurretEmplacement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.capturable_point.GrinchPointPenalty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "points"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.capturable_point.registerComponent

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

- grinch_common.cgf.capturable_point.ComponentProperty — DECLARES_METHOD → grinch_common.cgf.capturable_point.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.capturable_point.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.capturable_point.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.capturable_point.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.capturable_point.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.capturable_point.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.capturable_point.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.capturable_point.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.capturable_point.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.capturable_point.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.capturable_point.GrinchAnnouncementCooldownComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.capturable_point.GrinchBaseTurretComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.capturable_point.GrinchBaseTurretSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.capturable_point.GrinchCapturablePointComponentDescr — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.capturable_point.GrinchDefenceTurretEmplacement — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.capturable_point.GrinchPointPenalty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.capturable_point — IMPORTS → CGF (Runtime module namespace reference)
- grinch_common.cgf.capturable_point — IMPORTS → Triggers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:54Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 14 relationships.
