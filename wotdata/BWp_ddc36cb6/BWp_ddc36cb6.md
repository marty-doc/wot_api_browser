# _BWp runtime API

- Module: _BWp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:46Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### _BWp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "Array", 
    "FixedDict"
  ]
}

### _BWp.Array

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Array(arg0: BW::ScriptObject) -> BW::ScriptObject


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Array(arg0: BW::ScriptObject) -> BW::ScriptObject\n", 
    "kind": "native_callable"
  }
}

### _BWp.FixedDict

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

FixedDict(arg0: BW::ScriptObject) -> object


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "FixedDict(arg0: BW::ScriptObject) -> object\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:46Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
