# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/future/backports/email/__init__.py
- Source type: loose
- Package: 
- SHA-1: 8448844070933771bc8cd9d83d41420b43ab40ef
- Status: **SOURCE_PARSED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- __version__ — assignment (line 7)
- __all__ — assignment (line 8)
- message_from_string — function (line 26)
  - Arguments: s
- message_from_bytes — function (line 31)
  - Arguments: s
- message_from_file — function (line 36)
  - Arguments: fp
- message_from_binary_file — function (line 41)
  - Arguments: fp

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> __future__ (IMPORTS, line 3)
- __init__ -> __future__ (IMPORTS, line 4)
- __init__ -> future.utils (IMPORTS, line 5)
- __init__ -> future.backports.email.parser (IMPORTS, line 27)
- __init__ -> future.backports.email.parser (IMPORTS, line 32)
- __init__ -> future.backports.email.parser (IMPORTS, line 37)
- __init__ -> future.backports.email.parser (IMPORTS, line 42)

## Function and method calls

- __init__ -> surrogateescape.register_surrogateescape (line 6)
- message_from_string -> Parser().parsestr (line 28)
- message_from_string -> Parser (line 28)
- message_from_bytes -> BytesParser().parsebytes (line 33)
- message_from_bytes -> BytesParser (line 33)
- message_from_file -> Parser().parse (line 38)
- message_from_file -> Parser (line 38)
- message_from_binary_file -> BytesParser().parse (line 43)
- message_from_binary_file -> BytesParser (line 43)

## Attribute access

- surrogateescape.register_surrogateescape [LOAD] (line 6)
- Parser().parsestr [LOAD] (line 28)
- BytesParser().parsebytes [LOAD] (line 33)
- Parser().parse [LOAD] (line 38)
- BytesParser().parse [LOAD] (line 43)

## Control flow and exception handling

- RETURN in message_from_string (line 28)
- RETURN in message_from_bytes (line 33)
- RETURN in message_from_file (line 38)
- RETURN in message_from_binary_file (line 43)

## Name references

- surrogateescape in __init__ (line 6)
- Parser in message_from_string (line 28)
- args in message_from_string (line 28)
- kws in message_from_string (line 28)
- s in message_from_string (line 28)
- BytesParser in message_from_bytes (line 33)
- args in message_from_bytes (line 33)
- kws in message_from_bytes (line 33)
- s in message_from_bytes (line 33)
- Parser in message_from_file (line 38)
- args in message_from_file (line 38)
- kws in message_from_file (line 38)
- fp in message_from_file (line 38)
- BytesParser in message_from_binary_file (line 43)
- args in message_from_binary_file (line 43)
- kws in message_from_binary_file (line 43)
- fp in message_from_binary_file (line 43)
