# helpers.StubCollisionComponent runtime API

- Module: helpers.StubCollisionComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:55Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### helpers.StubCollisionComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CGF", 
    "Math", 
    "StubCollisionComponent", 
    "TankPartIndexes", 
    "TankPartNames", 
    "absolute_import", 
    "typing"
  ]
}

### helpers.StubCollisionComponent.StubCollisionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_BBOX_DISTANCE", 
    "_BBOX_MAX", 
    "_BBOX_MIN", 
    "_NORMAL", 
    "_SIZE", 
    "collideAllWorld", 
    "collideLocal", 
    "collideLocalPoint", 
    "collideLocalRecursively", 
    "collideShape", 
    "collideWorld", 
    "collideWorldRecursively", 
    "getBoundingBox", 
    "getColliderID", 
    "getParentPartIndex", 
    "getPartGameObject", 
    "getPartName", 
    "getPartTransform", 
    "getPartTransformProvider", 
    "hasAttachment", 
    "maxStaticPartIndex", 
    "partIndices", 
    "setOnAttachmentsUpdated", 
    "spaceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.StubCollisionComponent.StubCollisionComponent.collideAllWorld

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "start", 
      "end"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.collideLocal

- Kind: method
- Signature: (self, partIndex, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "partIndex", 
      "start", 
      "end"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.collideLocalPoint

- Kind: method
- Signature: (self, partIndex, point, maxDistance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "partIndex", 
      "point", 
      "maxDistance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.collideLocalRecursively

- Kind: method
- Signature: (self, partIndex, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "partIndex", 
      "start", 
      "end"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.collideShape

- Kind: method
- Signature: (self, partIndex, vertices, extent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "partIndex", 
      "vertices", 
      "extent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.collideWorld

- Kind: method
- Signature: (self, partIndex, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "partIndex", 
      "start", 
      "end"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.collideWorldRecursively

- Kind: method
- Signature: (self, partIndex, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "partIndex", 
      "start", 
      "end"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.getBoundingBox

- Kind: method
- Signature: (self, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.getColliderID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.getParentPartIndex

- Kind: method
- Signature: (self, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.getPartGameObject

- Kind: method
- Signature: (self, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.getPartName

- Kind: method
- Signature: (self, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.getPartTransform

- Kind: method
- Signature: (self, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.getPartTransformProvider

- Kind: method
- Signature: (self, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.hasAttachment

- Kind: method
- Signature: (self, partIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.maxStaticPartIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent"
}

### helpers.StubCollisionComponent.StubCollisionComponent.partIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent"
}

### helpers.StubCollisionComponent.StubCollisionComponent.setOnAttachmentsUpdated

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/StubCollisionComponent.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.StubCollisionComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.StubCollisionComponent.StubCollisionComponent"
}

### helpers.StubCollisionComponent.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.StubCollisionComponent.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.TankPartIndexes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.StubCollisionComponent.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.TankPartNames", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partName", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.StubCollisionComponent.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.StubCollisionComponent.TankPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 83, 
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

- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.collideAllWorld (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.collideLocal (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.collideLocalPoint (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.collideLocalRecursively (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.collideShape (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.collideWorld (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.collideWorldRecursively (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.getBoundingBox (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.getColliderID (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.getParentPartIndex (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.getPartGameObject (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.getPartName (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.getPartTransform (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.getPartTransformProvider (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.hasAttachment (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_METHOD → helpers.StubCollisionComponent.StubCollisionComponent.setOnAttachmentsUpdated (Runtime class dictionary)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_PROPERTY → helpers.StubCollisionComponent.StubCollisionComponent.maxStaticPartIndex (Runtime property descriptor)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_PROPERTY → helpers.StubCollisionComponent.StubCollisionComponent.partIndices (Runtime property descriptor)
- helpers.StubCollisionComponent.StubCollisionComponent — DECLARES_PROPERTY → helpers.StubCollisionComponent.StubCollisionComponent.spaceID (Runtime property descriptor)
- helpers.StubCollisionComponent.StubCollisionComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.StubCollisionComponent.TankPartIndexes — DECLARES_METHOD → helpers.StubCollisionComponent.TankPartIndexes.getName (Runtime class dictionary)
- helpers.StubCollisionComponent.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.StubCollisionComponent.TankPartNames — DECLARES_METHOD → helpers.StubCollisionComponent.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- helpers.StubCollisionComponent.TankPartNames — DECLARES_METHOD → helpers.StubCollisionComponent.TankPartNames.getIdx (Runtime class dictionary)
- helpers.StubCollisionComponent.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.StubCollisionComponent — IMPORTS → CGF (Runtime module namespace reference)
- helpers.StubCollisionComponent — IMPORTS → Math (Runtime module namespace reference)
- helpers.StubCollisionComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:55Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 28 relationships.
