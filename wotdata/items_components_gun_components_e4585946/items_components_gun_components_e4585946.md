# items.components.gun_components runtime API

- Module: items.components.gun_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:03Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### items.components.gun_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "GunShot", 
    "RecoilEffect", 
    "ReflectionMetaclass", 
    "SoftException", 
    "TYPE_CHECKING", 
    "Tuple", 
    "absolute_import", 
    "legacy_stuff", 
    "reflectedNamedTuple", 
    "with_metaclass"
  ]
}

### items.components.gun_components.GunShot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "defaultPortion", 
    "gravity", 
    "maxDistance", 
    "maxHeight", 
    "nominalMaxDistance", 
    "piercingPower", 
    "shell", 
    "speed"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

### items.components.gun_components.GunShot.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.gun_components.GunShot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_components.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.gun_components.RecoilEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

RecoilEffect(lodDist, amplitude, backoffTime, returnTime)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "amplitude", 
    "backoffTime", 
    "lodDist", 
    "returnTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.gun_components.RecoilEffect._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.gun_components.RecoilEffect", 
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

### items.components.gun_components.RecoilEffect._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new RecoilEffect object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.components.gun_components.RecoilEffect", 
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

### items.components.gun_components.RecoilEffect._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new RecoilEffect object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.components.gun_components.RecoilEffect", 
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

### items.components.gun_components.RecoilEffect.amplitude

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.gun_components.RecoilEffect"
}

### items.components.gun_components.RecoilEffect.backoffTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.gun_components.RecoilEffect"
}

### items.components.gun_components.RecoilEffect.lodDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.gun_components.RecoilEffect"
}

### items.components.gun_components.RecoilEffect.returnTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.gun_components.RecoilEffect"
}

### items.components.gun_components.ReflectionMetaclass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.gun_components.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### items.components.gun_components.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.gun_components.Tuple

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
    "__builtin__.tuple"
  ]
}

### items.components.gun_components.reflectedNamedTuple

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

### items.components.gun_components.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/patched_future.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.gun_components.GunShot — DECLARES_METHOD → items.components.gun_components.GunShot.copy (Runtime class dictionary)
- items.components.gun_components.GunShot — INHERITS → items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.components.gun_components.RecoilEffect — DECLARES_METHOD → items.components.gun_components.RecoilEffect._asdict (Runtime class dictionary)
- items.components.gun_components.RecoilEffect — DECLARES_METHOD → items.components.gun_components.RecoilEffect._make (Runtime class dictionary)
- items.components.gun_components.RecoilEffect — DECLARES_METHOD → items.components.gun_components.RecoilEffect._replace (Runtime class dictionary)
- items.components.gun_components.RecoilEffect — DECLARES_PROPERTY → items.components.gun_components.RecoilEffect.amplitude (Runtime property descriptor)
- items.components.gun_components.RecoilEffect — DECLARES_PROPERTY → items.components.gun_components.RecoilEffect.backoffTime (Runtime property descriptor)
- items.components.gun_components.RecoilEffect — DECLARES_PROPERTY → items.components.gun_components.RecoilEffect.lodDist (Runtime property descriptor)
- items.components.gun_components.RecoilEffect — DECLARES_PROPERTY → items.components.gun_components.RecoilEffect.returnTime (Runtime property descriptor)
- items.components.gun_components.RecoilEffect — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.gun_components.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.gun_components.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.components.gun_components.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.components.gun_components — IMPORTS → items.components.legacy_stuff (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:03Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 14 relationships.
