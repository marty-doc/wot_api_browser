# gui.shared.formatters.numbers runtime API

- Module: gui.shared.formatters.numbers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:47Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.shared.formatters.numbers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Callable", 
    "Optional", 
    "absolute_import", 
    "backport", 
    "formatInt", 
    "makeStringWithThousandSymbol"
  ]
}

### gui.shared.formatters.numbers.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### gui.shared.formatters.numbers.formatInt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "negativeOrZero", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/shared/formatters/numbers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.formatters.numbers.makeStringWithThousandSymbol

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "digitLimit", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "4", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/shared/formatters/numbers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.formatters.numbers.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.numbers.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- gui.shared.formatters.numbers — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:47Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
