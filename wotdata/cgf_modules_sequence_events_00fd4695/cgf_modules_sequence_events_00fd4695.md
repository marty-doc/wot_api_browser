# cgf_modules.sequence_events runtime API

- Module: cgf_modules.sequence_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:15Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### cgf_modules.sequence_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "sequenceSubscribe"
  ]
}

### cgf_modules.sequence_events.sequenceSubscribe

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sequenceSubscribe(arg0: int, arg1: unicode, arg2: Callable[[], None]) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "sequenceSubscribe(arg0: int, arg1: unicode, arg2: Callable[[], None]) -> None\n", 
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

- 2026-12-17T11:52:15Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 0 relationships.
