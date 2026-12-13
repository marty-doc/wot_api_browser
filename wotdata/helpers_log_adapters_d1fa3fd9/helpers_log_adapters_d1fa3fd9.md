# helpers.log.adapters runtime API

- Module: helpers.log.adapters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:20Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### helpers.log.adapters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "InstanceContextLoggerAdapter", 
    "LoggerAdapter", 
    "absolute_import", 
    "getWithContext", 
    "logging"
  ]
}

### helpers.log.adapters.InstanceContextLoggerAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "process"
  ], 
  "bases": [
    "helpers.log.adapters.LoggerAdapter"
  ]
}

### helpers.log.adapters.InstanceContextLoggerAdapter.process

- Kind: method
- Signature: (self, msg, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.log.adapters.InstanceContextLoggerAdapter"
}

### helpers.log.adapters.LoggerAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "critical", 
    "debug", 
    "error", 
    "info", 
    "log", 
    "warning"
  ], 
  "bases": [
    "logging.LoggerAdapter"
  ]
}

### helpers.log.adapters.LoggerAdapter.critical

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.log.adapters.LoggerAdapter"
}

### helpers.log.adapters.LoggerAdapter.debug

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.log.adapters.LoggerAdapter"
}

### helpers.log.adapters.LoggerAdapter.error

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.log.adapters.LoggerAdapter"
}

### helpers.log.adapters.LoggerAdapter.info

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.log.adapters.LoggerAdapter"
}

### helpers.log.adapters.LoggerAdapter.log

- Kind: method
- Signature: (self, level, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.log.adapters.LoggerAdapter"
}

### helpers.log.adapters.LoggerAdapter.warning

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.log.adapters.LoggerAdapter"
}

### helpers.log.adapters.getWithContext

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

- helpers.log.adapters.InstanceContextLoggerAdapter — DECLARES_METHOD → helpers.log.adapters.InstanceContextLoggerAdapter.process (Runtime class dictionary)
- helpers.log.adapters.InstanceContextLoggerAdapter — INHERITS → helpers.log.adapters.LoggerAdapter (Runtime class __bases__)
- helpers.log.adapters.LoggerAdapter — DECLARES_METHOD → helpers.log.adapters.LoggerAdapter.critical (Runtime class dictionary)
- helpers.log.adapters.LoggerAdapter — DECLARES_METHOD → helpers.log.adapters.LoggerAdapter.debug (Runtime class dictionary)
- helpers.log.adapters.LoggerAdapter — DECLARES_METHOD → helpers.log.adapters.LoggerAdapter.error (Runtime class dictionary)
- helpers.log.adapters.LoggerAdapter — DECLARES_METHOD → helpers.log.adapters.LoggerAdapter.info (Runtime class dictionary)
- helpers.log.adapters.LoggerAdapter — DECLARES_METHOD → helpers.log.adapters.LoggerAdapter.log (Runtime class dictionary)
- helpers.log.adapters.LoggerAdapter — DECLARES_METHOD → helpers.log.adapters.LoggerAdapter.warning (Runtime class dictionary)
- helpers.log.adapters.LoggerAdapter — INHERITS → logging.LoggerAdapter (Runtime class __bases__)
- helpers.log.adapters — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:20Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
