# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/libfuturize/fixes/fix_UserDict.pyc
- Source type: loose
- Package: 
- SHA-1: 58c5f48ee65c5436931857bf594fdcf0b3ac2662
- Status: **BYTECODE_DECOMPILED**
- Module: fix_UserDict

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- MAPPING — assignment (line 5)
- FixUserdict — class (line 7)
  - Bases: FixImports
- FixUserdict.BM_compatible — assignment (line 8)
- FixUserdict.keep_line_order — assignment (line 9)
- FixUserdict.mapping — assignment (line 10)
- FixUserdict.run_order — assignment (line 11)
- FixUserdict.build_pattern — method (line 13)
  - Arguments: self
- FixUserdict.compile_pattern — method (line 16)
  - Arguments: self
- FixUserdict.match — method (line 20)
  - Arguments: self; node
- FixUserdict.match.match — assignment (line 21)
- FixUserdict.match.results — assignment (line 22)
- FixUserdict.start_tree — method (line 29)
  - Arguments: self; tree; filename
- FixUserdict.transform — method (line 33)
  - Arguments: self; node; results
- FixUserdict.transform.import_mod — assignment (line 34)
- FixUserdict.transform.mod_name — assignment (line 36)
- FixUserdict.transform.new_name — assignment (line 37)
- FixUserdict.transform.results — assignment (line 42)
- FixUserdict.transform.bare_name — assignment (line 46)
- FixUserdict.transform.new_name — assignment (line 47)

## Imports and inheritance

- fix_UserDict -> lib2to3 (IMPORTS, line 2)
- fix_UserDict -> lib2to3.fixer_util (IMPORTS, line 3)
- fix_UserDict -> lib2to3.fixes.fix_imports (IMPORTS, line 4)
- fix_UserDict.FixUserdict -> FixImports (INHERITS, line 7)

## Function and method calls

- FixUserdict.build_pattern -> join (line 14)
- FixUserdict.build_pattern -> build_pattern (line 14)
- FixUserdict.compile_pattern -> self.build_pattern (line 17)
- FixUserdict.compile_pattern -> super().compile_pattern (line 18)
- FixUserdict.compile_pattern -> super (line 18)
- FixUserdict.match -> super (line 21)
- FixUserdict.match -> match (line 22)
- FixUserdict.match -> any (line 24)
- FixUserdict.match -> match (line 24)
- FixUserdict.match -> attr_chain (line 24)
- FixUserdict.start_tree -> super().start_tree (line 30)
- FixUserdict.start_tree -> super (line 30)
- FixUserdict.transform -> results.get (line 34)
- FixUserdict.transform -> unicode (line 37)
- FixUserdict.transform -> import_mod.replace (line 38)
- FixUserdict.transform -> Name (line 38)
- FixUserdict.transform -> self.match (line 42)
- FixUserdict.transform -> self.transform (line 44)
- FixUserdict.transform -> self.replace.get (line 47)
- FixUserdict.transform -> bare_name.replace (line 49)
- FixUserdict.transform -> Name (line 49)

## Attribute access

- join [LOAD] (line 14)
- self.mapping [LOAD] (line 14)
- self.PATTERN [STORE] (line 17)
- self.build_pattern [LOAD] (line 17)
- super().compile_pattern [LOAD] (line 18)
- super().match [LOAD] (line 21)
- super().start_tree [LOAD] (line 30)
- self.replace [STORE] (line 31)
- results.get [LOAD] (line 34)
- import_mod.value [LOAD] (line 36)
- self.mapping [LOAD] (line 37)
- import_mod.replace [LOAD] (line 38)
- import_mod.prefix [LOAD] (line 38)
- self.replace [LOAD] (line 40)
- self.match [LOAD] (line 42)
- self.transform [LOAD] (line 44)
- self.replace.get [LOAD] (line 47)
- self.replace [LOAD] (line 47)
- bare_name.value [LOAD] (line 47)
- bare_name.replace [LOAD] (line 49)
- bare_name.prefix [LOAD] (line 49)

## Control flow and exception handling

- RETURN in FixUserdict.build_pattern (line 14)
- ATTRIBUTE_ASSIGNMENT in FixUserdict.compile_pattern (line 17)
- IF in FixUserdict.match (line 23)
- IF in FixUserdict.match (line 24)
- RETURN in FixUserdict.match (line 25)
- RETURN in FixUserdict.match (line 26)
- RETURN in FixUserdict.match (line 27)
- ATTRIBUTE_ASSIGNMENT in FixUserdict.start_tree (line 31)
- IF in FixUserdict.transform (line 35)
- IF in FixUserdict.transform (line 39)
- IF in FixUserdict.transform (line 41)
- IF in FixUserdict.transform (line 43)
- IF in FixUserdict.transform (line 48)

## Name references

- True in FixUserdict (line 8)
- True in FixUserdict (line 9)
- MAPPING in FixUserdict (line 10)
- build_pattern in FixUserdict.build_pattern (line 14)
- self in FixUserdict.build_pattern (line 14)
- self in FixUserdict.compile_pattern (line 17)
- self in FixUserdict.compile_pattern (line 17)
- super in FixUserdict.compile_pattern (line 18)
- FixImports in FixUserdict.compile_pattern (line 18)
- self in FixUserdict.compile_pattern (line 18)
- super in FixUserdict.match (line 21)
- FixImports in FixUserdict.match (line 21)
- self in FixUserdict.match (line 21)
- match in FixUserdict.match (line 22)
- node in FixUserdict.match (line 22)
- results in FixUserdict.match (line 23)
- results in FixUserdict.match (line 24)
- any in FixUserdict.match (line 24)
- match in FixUserdict.match (line 24)
- obj in FixUserdict.match (line 24)
- attr_chain in FixUserdict.match (line 24)
- node in FixUserdict.match (line 24)
- False in FixUserdict.match (line 25)
- results in FixUserdict.match (line 26)
- False in FixUserdict.match (line 27)
- super in FixUserdict.start_tree (line 30)
- FixImports in FixUserdict.start_tree (line 30)
- self in FixUserdict.start_tree (line 30)
- tree in FixUserdict.start_tree (line 30)
- filename in FixUserdict.start_tree (line 30)
- self in FixUserdict.start_tree (line 31)
- results in FixUserdict.transform (line 34)
- import_mod in FixUserdict.transform (line 35)
- import_mod in FixUserdict.transform (line 36)
- unicode in FixUserdict.transform (line 37)
- self in FixUserdict.transform (line 37)
- mod_name in FixUserdict.transform (line 37)
- import_mod in FixUserdict.transform (line 38)
- Name in FixUserdict.transform (line 38)
- new_name in FixUserdict.transform (line 38)
- import_mod in FixUserdict.transform (line 38)
- results in FixUserdict.transform (line 39)
- self in FixUserdict.transform (line 40)
- mod_name in FixUserdict.transform (line 40)
- new_name in FixUserdict.transform (line 40)
- results in FixUserdict.transform (line 41)
- self in FixUserdict.transform (line 42)
- node in FixUserdict.transform (line 42)
- results in FixUserdict.transform (line 43)
- self in FixUserdict.transform (line 44)
- node in FixUserdict.transform (line 44)
- results in FixUserdict.transform (line 44)
- results in FixUserdict.transform (line 46)
- self in FixUserdict.transform (line 47)
- bare_name in FixUserdict.transform (line 47)
- new_name in FixUserdict.transform (line 48)
- bare_name in FixUserdict.transform (line 49)
- Name in FixUserdict.transform (line 49)
- new_name in FixUserdict.transform (line 49)
- bare_name in FixUserdict.transform (line 49)
