# gui.doc_loaders.WindowsStoredDataLoader runtime API

- Module: gui.doc_loaders.WindowsStoredDataLoader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:20Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.doc_loaders.WindowsStoredDataLoader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "Settings", 
    "WindowsStoredDataLoader", 
    "absolute_import", 
    "base64compat", 
    "lmap", 
    "pickle"
  ]
}

### gui.doc_loaders.WindowsStoredDataLoader.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.WindowsStoredDataLoader.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "flush", 
    "load"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader.flush

- Kind: method
- Signature: (self, mask, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader"
}

### gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader"
}

### gui.doc_loaders.WindowsStoredDataLoader.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader — DECLARES_METHOD → gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader.flush (Runtime class dictionary)
- gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader — DECLARES_METHOD → gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader.load (Runtime class dictionary)
- gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.doc_loaders.WindowsStoredDataLoader — IMPORTS → Settings (Runtime module namespace reference)
- gui.doc_loaders.WindowsStoredDataLoader — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- gui.doc_loaders.WindowsStoredDataLoader — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:20Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
