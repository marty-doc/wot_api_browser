# helpers.EffectMaterialCalculation runtime API

- Module: helpers.EffectMaterialCalculation
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:22Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### helpers.EffectMaterialCalculation

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AreaDestructibles", 
    "BigWorld", 
    "DESTRUCTIBLE_MATKIND", 
    "DESTR_TYPE_STRUCTURE", 
    "IS_EDITOR", 
    "SurfaceMaterial", 
    "absolute_import", 
    "calcEffectMaterialIndex", 
    "calcSurfaceMaterialNearPoint", 
    "isDestructibleBroken", 
    "material_kinds", 
    "namedtuple"
  ]
}

### helpers.EffectMaterialCalculation.DESTRUCTIBLE_MATKIND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DAMAGED_MAX", 
    "DAMAGED_MIN", 
    "MAX", 
    "MIN", 
    "NORMAL_MAX", 
    "NORMAL_MIN"
  ], 
  "bases": []
}

### helpers.EffectMaterialCalculation.DESTR_TYPE_STRUCTURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.EffectMaterialCalculation.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.EffectMaterialCalculation.SurfaceMaterial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SurfaceMaterial(point, surfaceNormal, matKind, effectIdx)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "effectIdx", 
    "matKind", 
    "point", 
    "surfaceNormal"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.EffectMaterialCalculation.SurfaceMaterial._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectMaterialCalculation.SurfaceMaterial", 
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

### helpers.EffectMaterialCalculation.SurfaceMaterial._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SurfaceMaterial object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.EffectMaterialCalculation.SurfaceMaterial", 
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

### helpers.EffectMaterialCalculation.SurfaceMaterial._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SurfaceMaterial object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.EffectMaterialCalculation.SurfaceMaterial", 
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

### helpers.EffectMaterialCalculation.SurfaceMaterial.effectIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectMaterialCalculation.SurfaceMaterial"
}

### helpers.EffectMaterialCalculation.SurfaceMaterial.matKind

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectMaterialCalculation.SurfaceMaterial"
}

### helpers.EffectMaterialCalculation.SurfaceMaterial.point

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectMaterialCalculation.SurfaceMaterial"
}

### helpers.EffectMaterialCalculation.SurfaceMaterial.surfaceNormal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectMaterialCalculation.SurfaceMaterial"
}

### helpers.EffectMaterialCalculation.calcEffectMaterialIndex

- Kind: function
- Signature: (matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "matKind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectMaterialCalculation.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EffectMaterialCalculation.calcSurfaceMaterialNearPoint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "point", 
      "normal", 
      "spaceID", 
      "defaultEffectMaterial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "ground"
    ], 
    "filename": "scripts/client/helpers/EffectMaterialCalculation.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EffectMaterialCalculation.isDestructibleBroken

- Kind: function
- Signature: (chunkID, itemIndex, matKind, itemFilename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "chunkID", 
      "itemIndex", 
      "matKind", 
      "itemFilename"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectMaterialCalculation.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.EffectMaterialCalculation.namedtuple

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

- helpers.EffectMaterialCalculation.SurfaceMaterial — DECLARES_METHOD → helpers.EffectMaterialCalculation.SurfaceMaterial._asdict (Runtime class dictionary)
- helpers.EffectMaterialCalculation.SurfaceMaterial — DECLARES_METHOD → helpers.EffectMaterialCalculation.SurfaceMaterial._make (Runtime class dictionary)
- helpers.EffectMaterialCalculation.SurfaceMaterial — DECLARES_METHOD → helpers.EffectMaterialCalculation.SurfaceMaterial._replace (Runtime class dictionary)
- helpers.EffectMaterialCalculation.SurfaceMaterial — DECLARES_PROPERTY → helpers.EffectMaterialCalculation.SurfaceMaterial.effectIdx (Runtime property descriptor)
- helpers.EffectMaterialCalculation.SurfaceMaterial — DECLARES_PROPERTY → helpers.EffectMaterialCalculation.SurfaceMaterial.matKind (Runtime property descriptor)
- helpers.EffectMaterialCalculation.SurfaceMaterial — DECLARES_PROPERTY → helpers.EffectMaterialCalculation.SurfaceMaterial.point (Runtime property descriptor)
- helpers.EffectMaterialCalculation.SurfaceMaterial — DECLARES_PROPERTY → helpers.EffectMaterialCalculation.SurfaceMaterial.surfaceNormal (Runtime property descriptor)
- helpers.EffectMaterialCalculation.SurfaceMaterial — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.EffectMaterialCalculation — IMPORTS → AreaDestructibles (Runtime module namespace reference)
- helpers.EffectMaterialCalculation — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.EffectMaterialCalculation — IMPORTS → material_kinds (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:22Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 11 relationships.
