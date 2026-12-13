# BWLogging runtime API

- Module: BWLogging
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:08Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### BWLogging

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BWLogRedirectionHandler", 
    "BWLogger", 
    "BigWorld", 
    "_bwRedirectionHandler", 
    "absolute_import", 
    "getBwHandler", 
    "init", 
    "json", 
    "logLevelToBigWorldFunction", 
    "logging", 
    "sys"
  ]
}

### BWLogging.BWLogRedirectionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "emit"
  ], 
  "bases": [
    "logging.Handler"
  ]
}

### BWLogging.BWLogRedirectionHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWLogging.BWLogRedirectionHandler"
}

### BWLogging.BWLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "HACK", 
    "NOTICE", 
    "TRACE", 
    "hack", 
    "notice", 
    "trace"
  ], 
  "bases": [
    "logging.Logger"
  ]
}

### BWLogging.BWLogger.hack

- Kind: method
- Signature: (self, msg, *args, **kw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWLogging.BWLogger"
}

### BWLogging.BWLogger.notice

- Kind: method
- Signature: (self, msg, *args, **kw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWLogging.BWLogger"
}

### BWLogging.BWLogger.trace

- Kind: method
- Signature: (self, msg, *args, **kw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BWLogging.BWLogger"
}

### BWLogging._bwRedirectionHandler

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "lock", 
      "type": "threading._RLock"
    }, 
    {
      "name": "_name", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "formatter", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogRedirectionHandler"
}

### BWLogging.getBwHandler

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BWLogging.init

- Kind: function
- Signature: ()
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

- BWLogging.BWLogRedirectionHandler — DECLARES_METHOD → BWLogging.BWLogRedirectionHandler.emit (Runtime class dictionary)
- BWLogging.BWLogRedirectionHandler — INHERITS → logging.Handler (Runtime class __bases__)
- BWLogging.BWLogger — DECLARES_METHOD → BWLogging.BWLogger.hack (Runtime class dictionary)
- BWLogging.BWLogger — DECLARES_METHOD → BWLogging.BWLogger.notice (Runtime class dictionary)
- BWLogging.BWLogger — DECLARES_METHOD → BWLogging.BWLogger.trace (Runtime class dictionary)
- BWLogging.BWLogger — INHERITS → logging.Logger (Runtime class __bases__)
- BWLogging — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogRedirectionHandler (Instance found in module global namespace)
- BWLogging — IMPORTS → BigWorld (Runtime module namespace reference)
- BWLogging — IMPORTS → json (Runtime module namespace reference)
- BWLogging — IMPORTS → logging (Runtime module namespace reference)
- BWLogging — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:20Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 11 relationships.
