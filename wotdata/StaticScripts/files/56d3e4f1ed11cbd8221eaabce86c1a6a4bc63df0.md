# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/libpasteurize/fixes/fix_add_all__future__imports.pyc
- Source type: loose
- Package: 
- SHA-1: 0c128e062c588e9fa3ccd83143b2e9583c44f4a3
- Status: **BYTECODE_DECOMPILED**
- Module: fix_add_all__future__imports

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FixAddAllFutureImports — class (line 5)
  - Bases: fixer_base.BaseFix
- FixAddAllFutureImports.BM_compatible — assignment (line 6)
- FixAddAllFutureImports.PATTERN — assignment (line 7)
- FixAddAllFutureImports.run_order — assignment (line 8)
- FixAddAllFutureImports.transform — method (line 10)
  - Arguments: self; node; results

## Imports and inheritance

- fix_add_all__future__imports -> lib2to3 (IMPORTS, line 2)
- fix_add_all__future__imports -> libfuturize.fixer_util (IMPORTS, line 3)
- fix_add_all__future__imports.FixAddAllFutureImports -> fixer_base.BaseFix (INHERITS, line 5)

## Function and method calls

- FixAddAllFutureImports.transform -> future_import (line 11)
- FixAddAllFutureImports.transform -> future_import (line 12)
- FixAddAllFutureImports.transform -> future_import (line 13)
- FixAddAllFutureImports.transform -> future_import (line 14)

## Attribute access


## Control flow and exception handling


## Name references

- True in FixAddAllFutureImports (line 6)
- future_import in FixAddAllFutureImports.transform (line 11)
- node in FixAddAllFutureImports.transform (line 11)
- future_import in FixAddAllFutureImports.transform (line 12)
- node in FixAddAllFutureImports.transform (line 12)
- future_import in FixAddAllFutureImports.transform (line 13)
- node in FixAddAllFutureImports.transform (line 13)
- future_import in FixAddAllFutureImports.transform (line 14)
- node in FixAddAllFutureImports.transform (line 14)
