# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/libfuturize/fixes/fix_execfile.pyc
- Source type: loose
- Package: 
- SHA-1: fba128a8a4a403a385c1477b2e7b8ec6f08965d6
- Status: **BYTECODE_DECOMPILED**
- Module: fix_execfile

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- expression — assignment (line 5)
- FixExecfile — class (line 7)
  - Bases: fixer_base.BaseFix
- FixExecfile.BM_compatible — assignment (line 8)
- FixExecfile.run_order — assignment (line 9)
- FixExecfile.PATTERN — assignment (line 10)
- FixExecfile.transform — method (line 12)
  - Arguments: self; node; results
- FixExecfile.transform.name — assignment (line 13)

## Imports and inheritance

- fix_execfile -> __future__ (IMPORTS, line 2)
- fix_execfile -> lib2to3 (IMPORTS, line 3)
- fix_execfile -> libfuturize.fixer_util (IMPORTS, line 4)
- fix_execfile.FixExecfile -> fixer_base.BaseFix (INHERITS, line 7)

## Function and method calls

- FixExecfile -> format (line 10)
- FixExecfile.transform -> touch_import_top (line 14)

## Attribute access

- format [LOAD] (line 10)
- name.value [LOAD] (line 14)

## Control flow and exception handling


## Name references

- True in FixExecfile (line 8)
- expression in FixExecfile (line 10)
- results in FixExecfile.transform (line 13)
- touch_import_top in FixExecfile.transform (line 14)
- name in FixExecfile.transform (line 14)
- node in FixExecfile.transform (line 14)
