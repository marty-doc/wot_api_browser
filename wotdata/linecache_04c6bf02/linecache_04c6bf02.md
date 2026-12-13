# linecache runtime API

- Module: linecache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:47Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### linecache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "cache", 
    "checkcache", 
    "clearcache", 
    "getline", 
    "getlines", 
    "os", 
    "sys", 
    "updatecache"
  ]
}

### linecache.checkcache

- Kind: function
- Signature: (filename=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### linecache.clearcache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### linecache.getline

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### linecache.getlines

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### linecache.updatecache

- Kind: function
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

- linecache — IMPORTS → os (Runtime module namespace reference)
- linecache — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:47Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 2 relationships.
