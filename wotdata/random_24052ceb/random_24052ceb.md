# _random runtime API

- Module: _random
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:49Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### _random

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Module implements the Mersenne Twister random number generator.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "Random"
  ]
}

### _random.Random

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Random() -> create a random number generator with its own internal state.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getrandbits", 
    "getstate", 
    "jumpahead", 
    "random", 
    "seed", 
    "setstate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- _random.Random — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:49Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 1 relationships.
