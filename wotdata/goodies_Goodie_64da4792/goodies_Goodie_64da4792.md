# goodies.Goodie runtime API

- Module: goodies.Goodie
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:47Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### goodies.Goodie

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Dict", 
    "GOODIE_STATE", 
    "Goodie", 
    "LOG_DEBUG_DEV", 
    "Tuple", 
    "absolute_import", 
    "chain", 
    "decrementExpirationsInOrder", 
    "mergeExpirationsInto", 
    "time", 
    "viewitems"
  ]
}

### goodies.Goodie.Dict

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
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### goodies.Goodie.GOODIE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "USED"
  ], 
  "bases": []
}

### goodies.Goodie.Goodie

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "counter", 
    "expirations", 
    "finishTime", 
    "isActive", 
    "isEffectFinished", 
    "isExpirable", 
    "isExpired", 
    "splitExpirations", 
    "state", 
    "toPdata", 
    "uid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### goodies.Goodie.Goodie.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodie.Goodie", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodie.Goodie.isEffectFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodie.Goodie", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodie.Goodie.isExpirable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodie.Goodie", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodie.Goodie.isExpired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodie.Goodie", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodie.Goodie.splitExpirations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodie.Goodie", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodie.Goodie.toPdata

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodie.Goodie", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodie.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### goodies.Goodie.Tuple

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

### goodies.Goodie.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### goodies.Goodie.decrementExpirationsInOrder

- Kind: function
- Signature: (amountToRemove, oldExpirations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "amountToRemove", 
      "oldExpirations"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodie.mergeExpirationsInto

- Kind: function
- Signature: (source, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "source", 
      "target"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodie.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- goodies.Goodie.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- goodies.Goodie.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- goodies.Goodie.Goodie — DECLARES_METHOD → goodies.Goodie.Goodie.isActive (Runtime class dictionary)
- goodies.Goodie.Goodie — DECLARES_METHOD → goodies.Goodie.Goodie.isEffectFinished (Runtime class dictionary)
- goodies.Goodie.Goodie — DECLARES_METHOD → goodies.Goodie.Goodie.isExpirable (Runtime class dictionary)
- goodies.Goodie.Goodie — DECLARES_METHOD → goodies.Goodie.Goodie.isExpired (Runtime class dictionary)
- goodies.Goodie.Goodie — DECLARES_METHOD → goodies.Goodie.Goodie.splitExpirations (Runtime class dictionary)
- goodies.Goodie.Goodie — DECLARES_METHOD → goodies.Goodie.Goodie.toPdata (Runtime class dictionary)
- goodies.Goodie.Goodie — INHERITS → __builtin__.object (Runtime class __bases__)
- goodies.Goodie.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- goodies.Goodie.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- goodies.Goodie — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:47Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 12 relationships.
