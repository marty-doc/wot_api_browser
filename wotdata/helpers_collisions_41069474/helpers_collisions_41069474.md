# helpers.collisions runtime API

- Module: helpers.collisions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:17Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### helpers.collisions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SegmentCollisionResultExt", 
    "absolute_import", 
    "namedtuple"
  ]
}

### helpers.collisions.SegmentCollisionResultExt

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SegmentCollisionResultExt(dist, hitAngleCos, matInfo, compName)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compName", 
    "dist", 
    "hitAngleCos", 
    "matInfo"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.collisions.SegmentCollisionResultExt._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.collisions.SegmentCollisionResultExt", 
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

### helpers.collisions.SegmentCollisionResultExt._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SegmentCollisionResultExt object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.collisions.SegmentCollisionResultExt", 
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

### helpers.collisions.SegmentCollisionResultExt._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SegmentCollisionResultExt object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.collisions.SegmentCollisionResultExt", 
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

### helpers.collisions.SegmentCollisionResultExt.compName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.collisions.SegmentCollisionResultExt"
}

### helpers.collisions.SegmentCollisionResultExt.dist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.collisions.SegmentCollisionResultExt"
}

### helpers.collisions.SegmentCollisionResultExt.hitAngleCos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.collisions.SegmentCollisionResultExt"
}

### helpers.collisions.SegmentCollisionResultExt.matInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.collisions.SegmentCollisionResultExt"
}

### helpers.collisions.namedtuple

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

- helpers.collisions.SegmentCollisionResultExt — DECLARES_METHOD → helpers.collisions.SegmentCollisionResultExt._asdict (Runtime class dictionary)
- helpers.collisions.SegmentCollisionResultExt — DECLARES_METHOD → helpers.collisions.SegmentCollisionResultExt._make (Runtime class dictionary)
- helpers.collisions.SegmentCollisionResultExt — DECLARES_METHOD → helpers.collisions.SegmentCollisionResultExt._replace (Runtime class dictionary)
- helpers.collisions.SegmentCollisionResultExt — DECLARES_PROPERTY → helpers.collisions.SegmentCollisionResultExt.compName (Runtime property descriptor)
- helpers.collisions.SegmentCollisionResultExt — DECLARES_PROPERTY → helpers.collisions.SegmentCollisionResultExt.dist (Runtime property descriptor)
- helpers.collisions.SegmentCollisionResultExt — DECLARES_PROPERTY → helpers.collisions.SegmentCollisionResultExt.hitAngleCos (Runtime property descriptor)
- helpers.collisions.SegmentCollisionResultExt — DECLARES_PROPERTY → helpers.collisions.SegmentCollisionResultExt.matInfo (Runtime property descriptor)
- helpers.collisions.SegmentCollisionResultExt — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:17Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 8 relationships.
