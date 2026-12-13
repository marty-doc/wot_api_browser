# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/libpasteurize/fixes/fix_throw.py
- Source type: loose
- Package: 
- SHA-1: 78bf83d1700b65f42dafdd760f389a45134a5d1c
- Status: **SOURCE_PARSED**
- Module: fix_throw

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FixThrow — class (line 7)
  - Bases: fixer_base.BaseFix
- FixThrow.PATTERN — assignment (line 8)
- FixThrow.transform — method (line 10)
  - Arguments: self; node; results
- FixThrow.transform.syms — assignment (line 11)
- FixThrow.transform.val — assignment (line 13)
- FixThrow.transform.kids — assignment (line 15)
- FixThrow.transform.args — assignment (line 20)

## Imports and inheritance

- fix_throw -> lib2to3 (IMPORTS, line 2)
- fix_throw -> lib2to3.pytree (IMPORTS, line 3)
- fix_throw -> lib2to3.pgen2 (IMPORTS, line 4)
- fix_throw -> lib2to3.fixer_util (IMPORTS, line 5)
- fix_throw.FixThrow -> fixer_base.BaseFix (INHERITS, line 7)

## Function and method calls

- FixThrow.transform -> Leaf (line 13)
- FixThrow.transform -> exc.clone (line 15)
- FixThrow.transform -> Comma (line 16)
- FixThrow.transform -> val.clone (line 17)
- FixThrow.transform -> Comma (line 18)
- FixThrow.transform -> trc.clone (line 19)

## Attribute access

- self.syms [LOAD] (line 11)
- token.NAME [LOAD] (line 13)
- val.prefix [STORE] (line 14)
- trc.prefix [STORE] (line 14)
- exc.clone [LOAD] (line 15)
- val.clone [LOAD] (line 17)
- trc.clone [LOAD] (line 19)
- args.children [STORE] (line 21)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in FixThrow.transform (line 14)
- ATTRIBUTE_ASSIGNMENT in FixThrow.transform (line 14)
- ATTRIBUTE_ASSIGNMENT in FixThrow.transform (line 21)

## Name references

- self in FixThrow.transform (line 11)
- results in FixThrow.transform (line 12)
- results in FixThrow.transform (line 12)
- results in FixThrow.transform (line 12)
- val in FixThrow.transform (line 13)
- val in FixThrow.transform (line 13)
- Leaf in FixThrow.transform (line 13)
- token in FixThrow.transform (line 13)
- val in FixThrow.transform (line 14)
- trc in FixThrow.transform (line 14)
- exc in FixThrow.transform (line 15)
- Comma in FixThrow.transform (line 16)
- val in FixThrow.transform (line 17)
- Comma in FixThrow.transform (line 18)
- trc in FixThrow.transform (line 19)
- results in FixThrow.transform (line 20)
- args in FixThrow.transform (line 21)
- kids in FixThrow.transform (line 21)
