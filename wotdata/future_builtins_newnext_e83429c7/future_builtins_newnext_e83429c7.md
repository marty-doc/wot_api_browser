# future.builtins.newnext runtime API

- Module: future.builtins.newnext
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:38Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### future.builtins.newnext

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SENTINEL", 
    "_builtin_next", 
    "newnext"
  ]
}

### future.builtins.newnext._builtin_next

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

next(iterator[, default])

Return the next item from the iterator. If default is given and the iterator
is exhausted, it is returned instead of raising StopIteration.

Attributes JSON:
{
  "callable": true
}

### future.builtins.newnext.newnext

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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:38Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
