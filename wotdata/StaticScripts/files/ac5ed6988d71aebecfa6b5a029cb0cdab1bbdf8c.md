# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/future/moves/html/__init__.py
- Source type: loose
- Package: 
- SHA-1: db6e313a885b025a940be91bbe93e50a147eef93
- Status: **SOURCE_PARSED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- __future_module__ — assignment (line 4)
- escape — function (line 9)
  - Arguments: s; quote
  - Defaults: Name(id='True', ctx=Load())
- escape.s — assignment (line 10)
- escape.s — assignment (line 11)
- escape.s — assignment (line 12)
- escape.s — assignment (line 14)
- escape.s — assignment (line 15)
- __all__ — assignment (line 19)

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> future.utils (IMPORTS, line 3)
- __init__ -> html (IMPORTS, line 6)

## Function and method calls

- escape -> s.replace (line 10)
- escape -> s.replace (line 11)
- escape -> s.replace (line 12)
- escape -> s.replace (line 14)
- escape -> s.replace (line 15)

## Attribute access

- s.replace [LOAD] (line 10)
- s.replace [LOAD] (line 11)
- s.replace [LOAD] (line 12)
- s.replace [LOAD] (line 14)
- s.replace [LOAD] (line 15)

## Control flow and exception handling

- IF in __init__ (line 5)
- IF in escape (line 13)
- RETURN in escape (line 16)

## Name references

- True in __init__ (line 4)
- PY3 in __init__ (line 5)
- s in escape (line 10)
- s in escape (line 11)
- s in escape (line 12)
- quote in escape (line 13)
- s in escape (line 14)
- s in escape (line 15)
- s in escape (line 16)
