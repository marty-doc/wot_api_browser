# helpers.func_utils runtime API

- Module: helpers.func_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:17Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### helpers.func_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "FLASH_IMG_PREFIX", 
    "IS_DEVELOPMENT", 
    "LOG_DEBUG", 
    "absolute_import", 
    "callMethod", 
    "callback", 
    "debugDelay", 
    "freeze", 
    "intern", 
    "isDeveloperFunc", 
    "logFunc", 
    "oncePerPeriod", 
    "partial", 
    "replaceImgPrefix", 
    "sleep", 
    "time", 
    "wraps"
  ]
}

### helpers.func_utils.FLASH_IMG_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.func_utils.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.func_utils.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.func_utils.callMethod

- Kind: function
- Signature: (obj, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.func_utils.callback

- Kind: function
- Signature: (delay, obj, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.func_utils.debugDelay

- Kind: function
- Signature: (timeLag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.func_utils.freeze

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.func_utils.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true
}

### helpers.func_utils.isDeveloperFunc

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.func_utils.logFunc

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.func_utils.oncePerPeriod

- Kind: function
- Signature: (period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.func_utils.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.func_utils.replaceImgPrefix

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.func_utils.sleep

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sleep(seconds)

Delay execution for a given number of seconds.  The argument may be
a floating point number for subsecond precision.

Attributes JSON:
{
  "callable": true
}

### helpers.func_utils.time

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

Attributes JSON:
{
  "callable": true
}

### helpers.func_utils.wraps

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

- helpers.func_utils.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.func_utils — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:17Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 2 relationships.
