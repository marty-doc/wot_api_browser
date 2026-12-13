# bwdebug runtime API

- Module: bwdebug
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:20Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### bwdebug

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "CRITICAL_MSG", 
    "DEBUG_MSG", 
    "ERROR_MSG", 
    "HACK_MSG", 
    "INFO_MSG", 
    "NOTICE_MSG", 
    "TRACE_MSG", 
    "WARNING_MSG", 
    "_printMessage", 
    "absolute_import", 
    "defaultOutputMethod", 
    "getClassName", 
    "getOutputMethod", 
    "printPath", 
    "print_function", 
    "sys"
  ]
}

### bwdebug.CRITICAL_MSG

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bwdebug.DEBUG_MSG

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bwdebug.ERROR_MSG

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bwdebug.HACK_MSG

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bwdebug.INFO_MSG

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bwdebug.NOTICE_MSG

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bwdebug.TRACE_MSG

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bwdebug.WARNING_MSG

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bwdebug._printMessage

- Kind: function
- Signature: (outputMethod, args, printPathArg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bwdebug.defaultOutputMethod

- Kind: function
- Signature: (category, message, metaData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bwdebug.getClassName

- Kind: function
- Signature: (f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bwdebug.getOutputMethod

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bwdebug.printPath

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- bwdebug — IMPORTS → BigWorld (Runtime module namespace reference)
- bwdebug — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:20Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 2 relationships.
