# warnings runtime API

- Module: warnings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:06Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### warnings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "WarningMessage", 
    "_OptionError", 
    "_getaction", 
    "_getcategory", 
    "_processoptions", 
    "_setoption", 
    "_show_warning", 
    "catch_warnings", 
    "default_action", 
    "defaultaction", 
    "filters", 
    "filterwarnings", 
    "formatwarning", 
    "linecache", 
    "once_registry", 
    "onceregistry", 
    "resetwarnings", 
    "showwarning", 
    "simplefilter", 
    "sys", 
    "types", 
    "warn", 
    "warn_explicit", 
    "warnpy3k"
  ]
}

### warnings.WarningMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_WARNING_DETAILS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### warnings._OptionError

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

### warnings._getaction

- Kind: function
- Signature: (action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### warnings._getcategory

- Kind: function
- Signature: (category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### warnings._processoptions

- Kind: function
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### warnings._setoption

- Kind: function
- Signature: (arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### warnings._show_warning

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### warnings.catch_warnings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### warnings.default_action

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### warnings.defaultaction

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### warnings.filterwarnings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### warnings.formatwarning

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### warnings.resetwarnings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### warnings.showwarning

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### warnings.simplefilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### warnings.warn

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Issue a warning, or maybe ignore it or raise an exception.

Attributes JSON:
{
  "callable": true
}

### warnings.warn_explicit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Low-level inferface to warnings functionality.

Attributes JSON:
{
  "callable": true
}

### warnings.warnpy3k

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

- warnings.WarningMessage — INHERITS → __builtin__.object (Runtime class __bases__)
- warnings._OptionError — INHERITS → exceptions.Exception (Runtime class __bases__)
- warnings.catch_warnings — INHERITS → __builtin__.object (Runtime class __bases__)
- warnings — IMPORTS → linecache (Runtime module namespace reference)
- warnings — IMPORTS → sys (Runtime module namespace reference)
- warnings — IMPORTS → types (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:06Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 6 relationships.
