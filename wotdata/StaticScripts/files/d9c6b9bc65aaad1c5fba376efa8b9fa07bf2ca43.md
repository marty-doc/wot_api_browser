# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/libpasteurize/fixes/fix_division.py
- Source type: loose
- Package: 
- SHA-1: 4def8e6e4b2b168f3a4eb688fc9aed37e6435e1a
- Status: **SOURCE_PARSED**
- Module: fix_division

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- match_division — function (line 5)
  - Arguments: node
- match_division.slash — assignment (line 6)
- FixDivision — class (line 10)
  - Bases: fixer_base.BaseFix
- FixDivision.run_order — assignment (line 11)
- FixDivision.match — method (line 13)
  - Arguments: self; node
- FixDivision.transform — method (line 16)
  - Arguments: self; node; results

## Imports and inheritance

- fix_division -> lib2to3 (IMPORTS, line 2)
- fix_division -> libfuturize.fixer_util (IMPORTS, line 3)
- fix_division.FixDivision -> fixer_base.BaseFix (INHERITS, line 10)

## Function and method calls

- FixDivision.match -> match_division (line 14)
- FixDivision.transform -> future_import (line 17)

## Attribute access

- token.SLASH [LOAD] (line 6)
- node.type [LOAD] (line 7)
- node.next_sibling.type [LOAD] (line 7)
- node.next_sibling [LOAD] (line 7)
- node.prev_sibling.type [LOAD] (line 7)
- node.prev_sibling [LOAD] (line 7)

## Control flow and exception handling

- RETURN in match_division (line 7)
- RETURN in FixDivision.match (line 14)

## Name references

- token in match_division (line 6)
- node in match_division (line 7)
- slash in match_division (line 7)
- node in match_division (line 7)
- slash in match_division (line 7)
- node in match_division (line 7)
- slash in match_division (line 7)
- match_division in FixDivision.match (line 14)
- node in FixDivision.match (line 14)
- future_import in FixDivision.transform (line 17)
- node in FixDivision.transform (line 17)
