# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/libpasteurize/fixes/fix_imports2.pyc
- Source type: loose
- Package: 
- SHA-1: 77d3e1b78ef276d6008f315bb8ea10d7801312fd
- Status: **BYTECODE_DECOMPILED**
- Module: fix_imports2

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TK_BASE_NAMES — assignment (line 5)
- PY2MODULES — assignment (line 6)
- MAPPING — assignment (line 21)
- simple_name — assignment (line 29)
- simple_attr — assignment (line 30)
- simple_using — assignment (line 31)
- dotted_name — assignment (line 32)
- power_twoname — assignment (line 33)
- power_onename — assignment (line 34)
- from_import — assignment (line 35)
- name_import — assignment (line 36)
- name_import_rename — assignment (line 37)
- from_import_rename — assignment (line 38)
- all_modules_subpattern — function (line 40)
- all_modules_subpattern.names_dot_attrs — assignment (line 41)
- all_modules_subpattern.ret — assignment (line 42)
- build_import_pattern — function (line 48)
  - Arguments: mapping1; mapping2
- build_import_pattern.s_name — assignment (line 52)
- build_import_pattern.s_attr — assignment (line 53)
- build_import_pattern.d_name — assignment (line 54)
- FixImports2 — class (line 68)
  - Bases: fixer_base.BaseFix
- FixImports2.run_order — assignment (line 69)
- FixImports2.PATTERN — assignment (line 70)
- FixImports2.transform — method (line 72)
  - Arguments: self; node; results

## Imports and inheritance

- fix_imports2 -> lib2to3 (IMPORTS, line 2)
- fix_imports2 -> lib2to3.fixer_util (IMPORTS, line 3)
- fix_imports2 -> libfuturize.fixer_util (IMPORTS, line 4)
- fix_imports2.FixImports2 -> fixer_base.BaseFix (INHERITS, line 68)

## Function and method calls

- all_modules_subpattern -> mod.split (line 41)
- all_modules_subpattern -> join (line 42)
- all_modules_subpattern -> join (line 44)
- build_import_pattern -> all_modules_subpattern (line 49)
- build_import_pattern -> mapping1.items (line 50)
- build_import_pattern -> py3k.split (line 51)
- FixImports2 -> join (line 70)
- FixImports2 -> build_import_pattern (line 70)
- FixImports2.transform -> touch_import_top (line 73)

## Attribute access

- mod.split [LOAD] (line 41)
- join [LOAD] (line 42)
- join [LOAD] (line 44)
- mapping1.items [LOAD] (line 50)
- py3k.split [LOAD] (line 51)
- join [LOAD] (line 70)

## Control flow and exception handling

- AUGMENTED_ASSIGNMENT in all_modules_subpattern (line 43)
- AUGMENTED_ASSIGNMENT in all_modules_subpattern (line 44)
- RETURN in all_modules_subpattern (line 45)
- YIELD in build_import_pattern (line 49)
- FOR in build_import_pattern (line 50)
- YIELD in build_import_pattern (line 55)
- YIELD in build_import_pattern (line 56)
- IF in build_import_pattern (line 57)
- YIELD in build_import_pattern (line 58)
- YIELD in build_import_pattern (line 59)
- YIELD in build_import_pattern (line 60)
- YIELD in build_import_pattern (line 61)

## Name references

- TK_BASE_NAMES in fix_imports2 (line 15)
- TK_BASE_NAMES in fix_imports2 (line 17)
- TK_BASE_NAMES in fix_imports2 (line 18)
- mod in all_modules_subpattern (line 41)
- MAPPING in all_modules_subpattern (line 41)
- dotted_name in all_modules_subpattern (line 42)
- simple_name in all_modules_subpattern (line 42)
- mod in all_modules_subpattern (line 42)
- simple_attr in all_modules_subpattern (line 42)
- mod in all_modules_subpattern (line 42)
- names_dot_attrs in all_modules_subpattern (line 42)
- simple_name in all_modules_subpattern (line 44)
- mod in all_modules_subpattern (line 44)
- names_dot_attrs in all_modules_subpattern (line 44)
- mod in all_modules_subpattern (line 44)
- ret in all_modules_subpattern (line 45)
- from_import in build_import_pattern (line 49)
- all_modules_subpattern in build_import_pattern (line 49)
- mapping1 in build_import_pattern (line 50)
- py3k in build_import_pattern (line 51)
- simple_name in build_import_pattern (line 52)
- name in build_import_pattern (line 52)
- simple_attr in build_import_pattern (line 53)
- attr in build_import_pattern (line 53)
- dotted_name in build_import_pattern (line 54)
- s_name in build_import_pattern (line 54)
- s_attr in build_import_pattern (line 54)
- name_import in build_import_pattern (line 55)
- d_name in build_import_pattern (line 55)
- power_twoname in build_import_pattern (line 56)
- s_name in build_import_pattern (line 56)
- s_attr in build_import_pattern (line 56)
- attr in build_import_pattern (line 57)
- name_import in build_import_pattern (line 58)
- s_name in build_import_pattern (line 58)
- power_onename in build_import_pattern (line 59)
- s_name in build_import_pattern (line 59)
- name_import_rename in build_import_pattern (line 60)
- d_name in build_import_pattern (line 60)
- from_import_rename in build_import_pattern (line 61)
- s_name in build_import_pattern (line 61)
- s_attr in build_import_pattern (line 62)
- s_attr in build_import_pattern (line 63)
- s_attr in build_import_pattern (line 64)
- s_attr in build_import_pattern (line 65)
- build_import_pattern in FixImports2 (line 70)
- MAPPING in FixImports2 (line 70)
- PY2MODULES in FixImports2 (line 70)
- touch_import_top in FixImports2.transform (line 73)
- node in FixImports2.transform (line 73)
