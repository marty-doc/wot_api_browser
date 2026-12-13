# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/http/client.py
- Source type: loose
- Package: 
- SHA-1: c906b586208b652202b8a825df9024b373ff48ce
- Status: **SOURCE_PARSED**
- Module: client

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments


## Imports and inheritance

- client -> __future__ (IMPORTS, line 2)
- client -> sys (IMPORTS, line 3)
- client -> httplib (IMPORTS, line 4)
- client -> httplib (IMPORTS, line 5)
- client -> httplib (IMPORTS, line 6)
- client -> httplib (IMPORTS, line 8)
- client -> httplib (IMPORTS, line 13)

## Function and method calls


## Attribute access


## Control flow and exception handling

- TRY_EXCEPT in client (line 7)
- EXCEPT in client (line 9)
- TRY_EXCEPT in client (line 12)
- EXCEPT in client (line 14)

## Name references

- ImportError in client (line 9)
- ImportError in client (line 14)
