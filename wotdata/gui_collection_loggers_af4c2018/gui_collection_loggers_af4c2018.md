# gui.collection.loggers runtime API

- Module: gui.collection.loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:48Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.collection.loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getCdnCacheLogger", 
    "getLocalCacheLogger", 
    "getLogger", 
    "logging"
  ]
}

### gui.collection.loggers.getCdnCacheLogger

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.loggers.getLocalCacheLogger

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.collection.loggers.getLogger

- Kind: function
- Signature: (loggerName)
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

- gui.collection.loggers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:57Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 1 relationships.
