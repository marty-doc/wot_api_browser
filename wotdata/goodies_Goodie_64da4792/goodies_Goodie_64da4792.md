# goodies.Goodie runtime API

- Module: goodies.Goodie
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:25Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### goodies.Goodie

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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
  "attribute_count": 20, 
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
  "attribute_count": 5, 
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
  "attribute_count": 16, 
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
  "owner_class": "goodies.Goodie.Goodie"
}

### goodies.Goodie.Goodie.isEffectFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodie.Goodie"
}

### goodies.Goodie.Goodie.isExpirable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodie.Goodie"
}

### goodies.Goodie.Goodie.isExpired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodie.Goodie"
}

### goodies.Goodie.Goodie.splitExpirations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodie.Goodie"
}

### goodies.Goodie.Goodie.toPdata

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodie.Goodie"
}

### goodies.Goodie.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### goodies.Goodie.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "attribute_count": 6, 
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
  "callable": true
}

### goodies.Goodie.mergeExpirationsInto

- Kind: function
- Signature: (source, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### goodies.Goodie.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- 2026-12-12T22:41:50Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 12 relationships.
