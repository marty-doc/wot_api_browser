# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/libfuturize/fixes/fix_xrange_with_import.pyc
- Source type: loose
- Package: 
- SHA-1: bf41965248eb412dd1ee51d86ee217e6a9462e27
- Status: **BYTECODE_DECOMPILED**
- Module: fix_xrange_with_import

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FixXrangeWithImport — class (line 5)
  - Bases: FixXrange
- FixXrangeWithImport.transform — method (line 7)
  - Arguments: self; node; results
- FixXrangeWithImport.transform.result — assignment (line 8)

## Imports and inheritance

- fix_xrange_with_import -> lib2to3.fixes.fix_xrange (IMPORTS, line 2)
- fix_xrange_with_import -> libfuturize.fixer_util (IMPORTS, line 3)
- fix_xrange_with_import.FixXrangeWithImport -> FixXrange (INHERITS, line 5)

## Function and method calls

- FixXrangeWithImport.transform -> super().transform (line 8)
- FixXrangeWithImport.transform -> super (line 8)
- FixXrangeWithImport.transform -> touch_import_top (line 9)

## Attribute access

- super().transform [LOAD] (line 8)

## Control flow and exception handling

- RETURN in FixXrangeWithImport.transform (line 10)

## Name references

- super in FixXrangeWithImport.transform (line 8)
- FixXrangeWithImport in FixXrangeWithImport.transform (line 8)
- self in FixXrangeWithImport.transform (line 8)
- node in FixXrangeWithImport.transform (line 8)
- results in FixXrangeWithImport.transform (line 8)
- touch_import_top in FixXrangeWithImport.transform (line 9)
- node in FixXrangeWithImport.transform (line 9)
- result in FixXrangeWithImport.transform (line 10)
