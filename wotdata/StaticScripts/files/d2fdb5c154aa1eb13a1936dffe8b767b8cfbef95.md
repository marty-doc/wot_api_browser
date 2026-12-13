# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/future/backports/total_ordering.pyc
- Source type: loose
- Package: 
- SHA-1: 4a742238741d9a9d395b7914ae6dfb935531202a
- Status: **BYTECODE_DECOMPILED**
- Module: total_ordering

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- total_ordering — function (line 7)
  - Arguments: cls
- total_ordering.convert — assignment (line 8)
- total_ordering.roots — assignment (line 12)
- total_ordering.root — assignment (line 15)

## Imports and inheritance

- total_ordering -> sys (IMPORTS, line 2)
- total_ordering -> functools (IMPORTS, line 4)

## Function and method calls

- total_ordering -> set (line 12)
- total_ordering -> dir (line 12)
- total_ordering -> set (line 12)
- total_ordering -> ValueError (line 14)
- total_ordering -> max (line 15)
- total_ordering -> getattr (line 19)
- total_ordering -> setattr (line 20)

## Attribute access

- sys.version_info [LOAD] (line 3)
- opfunc.__name__ [STORE] (line 18)
- opfunc.__doc__ [STORE] (line 19)
- getattr().__doc__ [LOAD] (line 19)

## Control flow and exception handling

- IF in total_ordering (line 3)
- IF in total_ordering (line 13)
- RAISE in total_ordering (line 14)
- FOR in total_ordering (line 16)
- IF in total_ordering (line 17)
- ATTRIBUTE_ASSIGNMENT in total_ordering (line 18)
- ATTRIBUTE_ASSIGNMENT in total_ordering (line 19)
- RETURN in total_ordering (line 22)

## Name references

- sys in total_ordering (line 3)
- self in total_ordering (line 8)
- other in total_ordering (line 8)
- self in total_ordering (line 8)
- other in total_ordering (line 8)
- self in total_ordering (line 8)
- other in total_ordering (line 8)
- self in total_ordering (line 8)
- other in total_ordering (line 8)
- self in total_ordering (line 8)
- other in total_ordering (line 8)
- self in total_ordering (line 9)
- other in total_ordering (line 9)
- self in total_ordering (line 9)
- other in total_ordering (line 9)
- self in total_ordering (line 9)
- other in total_ordering (line 9)
- self in total_ordering (line 9)
- other in total_ordering (line 9)
- self in total_ordering (line 9)
- other in total_ordering (line 9)
- self in total_ordering (line 10)
- other in total_ordering (line 10)
- self in total_ordering (line 10)
- other in total_ordering (line 10)
- self in total_ordering (line 10)
- other in total_ordering (line 10)
- self in total_ordering (line 10)
- other in total_ordering (line 10)
- self in total_ordering (line 10)
- other in total_ordering (line 10)
- self in total_ordering (line 11)
- other in total_ordering (line 11)
- self in total_ordering (line 11)
- other in total_ordering (line 11)
- self in total_ordering (line 11)
- other in total_ordering (line 11)
- self in total_ordering (line 11)
- other in total_ordering (line 11)
- self in total_ordering (line 11)
- other in total_ordering (line 11)
- set in total_ordering (line 12)
- dir in total_ordering (line 12)
- cls in total_ordering (line 12)
- set in total_ordering (line 12)
- convert in total_ordering (line 12)
- roots in total_ordering (line 13)
- ValueError in total_ordering (line 14)
- max in total_ordering (line 15)
- roots in total_ordering (line 15)
- convert in total_ordering (line 16)
- root in total_ordering (line 16)
- opname in total_ordering (line 17)
- roots in total_ordering (line 17)
- opfunc in total_ordering (line 18)
- opname in total_ordering (line 18)
- opfunc in total_ordering (line 19)
- getattr in total_ordering (line 19)
- int in total_ordering (line 19)
- opname in total_ordering (line 19)
- setattr in total_ordering (line 20)
- cls in total_ordering (line 20)
- opname in total_ordering (line 20)
- opfunc in total_ordering (line 20)
- cls in total_ordering (line 22)
