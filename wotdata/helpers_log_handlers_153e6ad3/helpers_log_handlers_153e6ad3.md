# helpers.log.handlers runtime API

- Module: helpers.log.handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:20Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### helpers.log.handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "FastStringIO", 
    "WotExtendedFormatter", 
    "WotFormatter", 
    "WotLogHandler", 
    "_LOG_LEVEL_2_BW_FUNCTION", 
    "absolute_import", 
    "closing", 
    "logging", 
    "print_function", 
    "sys", 
    "traceback", 
    "viewitems"
  ]
}

### helpers.log.handlers.FastStringIO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

StringIO([s]) -- Return a StringIO-like stream for reading or writing

Attributes JSON:
{
  "callable": true
}

### helpers.log.handlers.WotExtendedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "formatException"
  ], 
  "bases": [
    "helpers.log.handlers.WotFormatter"
  ]
}

### helpers.log.handlers.WotExtendedFormatter.formatException

- Kind: method
- Signature: (self, ei)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.log.handlers.WotExtendedFormatter"
}

### helpers.log.handlers.WotFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "formatException"
  ], 
  "bases": [
    "logging.Formatter"
  ]
}

### helpers.log.handlers.WotFormatter.formatException

- Kind: method
- Signature: (self, ei)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.log.handlers.WotFormatter"
}

### helpers.log.handlers.WotLogHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "emit"
  ], 
  "bases": [
    "logging.Handler"
  ]
}

### helpers.log.handlers.WotLogHandler.emit

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.log.handlers.WotLogHandler"
}

### helpers.log.handlers.closing

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.log.handlers.viewitems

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

- helpers.log.handlers.WotExtendedFormatter — DECLARES_METHOD → helpers.log.handlers.WotExtendedFormatter.formatException (Runtime class dictionary)
- helpers.log.handlers.WotExtendedFormatter — INHERITS → helpers.log.handlers.WotFormatter (Runtime class __bases__)
- helpers.log.handlers.WotFormatter — DECLARES_METHOD → helpers.log.handlers.WotFormatter.formatException (Runtime class dictionary)
- helpers.log.handlers.WotFormatter — INHERITS → logging.Formatter (Runtime class __bases__)
- helpers.log.handlers.WotLogHandler — DECLARES_METHOD → helpers.log.handlers.WotLogHandler.emit (Runtime class dictionary)
- helpers.log.handlers.WotLogHandler — INHERITS → logging.Handler (Runtime class __bases__)
- helpers.log.handlers.closing — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.log.handlers — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.log.handlers — IMPORTS → logging (Runtime module namespace reference)
- helpers.log.handlers — IMPORTS → sys (Runtime module namespace reference)
- helpers.log.handlers — IMPORTS → traceback (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:20Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 11 relationships.
