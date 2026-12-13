# account_helpers.persistent_caches runtime API

- Module: account_helpers.persistent_caches
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:07Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### account_helpers.persistent_caches

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "SimpleCache", 
    "SoftException", 
    "absolute_import", 
    "base64compat", 
    "cacheFileName", 
    "constants", 
    "os", 
    "pickle", 
    "readFile", 
    "unicode_from_utf8", 
    "weakref", 
    "writeFile"
  ]
}

### account_helpers.persistent_caches.SimpleCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_SimpleCache__load", 
    "clear", 
    "get", 
    "getAccount", 
    "getData", 
    "getDescr", 
    "getFileName", 
    "save", 
    "setAccount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.persistent_caches.SimpleCache._SimpleCache__load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.getAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.getDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.getFileName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.save

- Kind: method
- Signature: (self, descr, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.setAccount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### account_helpers.persistent_caches.cacheFileName

- Kind: function
- Signature: (account, cacheType, cacheName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.persistent_caches.readFile

- Kind: function
- Signature: (filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.persistent_caches.unicode_from_utf8

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.persistent_caches.writeFile

- Kind: function
- Signature: (filename, data)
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

- account_helpers.persistent_caches.SimpleCache — DECLARES_METHOD → account_helpers.persistent_caches.SimpleCache._SimpleCache__load (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache — DECLARES_METHOD → account_helpers.persistent_caches.SimpleCache.clear (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache — DECLARES_METHOD → account_helpers.persistent_caches.SimpleCache.get (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache — DECLARES_METHOD → account_helpers.persistent_caches.SimpleCache.getAccount (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache — DECLARES_METHOD → account_helpers.persistent_caches.SimpleCache.getData (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache — DECLARES_METHOD → account_helpers.persistent_caches.SimpleCache.getDescr (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache — DECLARES_METHOD → account_helpers.persistent_caches.SimpleCache.getFileName (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache — DECLARES_METHOD → account_helpers.persistent_caches.SimpleCache.save (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache — DECLARES_METHOD → account_helpers.persistent_caches.SimpleCache.setAccount (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.persistent_caches.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- account_helpers.persistent_caches — IMPORTS → BigWorld (Runtime module namespace reference)
- account_helpers.persistent_caches — IMPORTS → constants (Runtime module namespace reference)
- account_helpers.persistent_caches — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- account_helpers.persistent_caches — IMPORTS → os (Runtime module namespace reference)
- account_helpers.persistent_caches — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)
- account_helpers.persistent_caches — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:07Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 17 relationships.
