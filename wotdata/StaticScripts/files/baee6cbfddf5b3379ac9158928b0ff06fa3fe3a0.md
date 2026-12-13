# Static script analysis

- Source: scripts/common/items/named_vector.pyc
- Source type: loose
- Package: 
- SHA-1: 21970bfbdf77103f44e43090bff7389ca960e6ab
- Status: **BYTECODE_DECOMPILED**
- Module: named_vector

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- __all__ — assignment (line 5)
- NamedVector — class (line 7)
  - Bases: defaultdict
- NamedVector.__init__ — method (line 9)
  - Arguments: self; default_factory; args
  - Defaults: Name(id='int', ctx=Load()); Name(id='None', ctx=Load())
- NamedVector.__add__ — method (line 12)
  - Arguments: self; other
- NamedVector.__add__.r — assignment (line 13)
- NamedVector.__iadd__ — method (line 17)
  - Arguments: self; other
- NamedVector.__radd__ — assignment (line 23)
- NamedVector.__sub__ — method (line 25)
  - Arguments: self; other
- NamedVector.__sub__.r — assignment (line 26)
- NamedVector.__isub__ — method (line 30)
  - Arguments: self; other
- NamedVector.__rsub__ — assignment (line 36)

## Imports and inheritance

- named_vector -> __future__ (IMPORTS, line 2)
- named_vector -> collections (IMPORTS, line 3)
- named_vector -> future.utils (IMPORTS, line 4)
- named_vector.NamedVector -> defaultdict (INHERITS, line 7)

## Function and method calls

- NamedVector.__init__ -> super().__init__ (line 10)
- NamedVector.__init__ -> super (line 10)
- NamedVector.__add__ -> NamedVector (line 13)
- NamedVector.__add__ -> iteritems (line 13)
- NamedVector.__iadd__ -> iteritems (line 18)
- NamedVector.__sub__ -> NamedVector (line 26)
- NamedVector.__sub__ -> iteritems (line 26)
- NamedVector.__isub__ -> iteritems (line 31)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self.default_factory [LOAD] (line 13)
- self.default_factory [LOAD] (line 26)

## Control flow and exception handling

- AUGMENTED_ASSIGNMENT in NamedVector.__add__ (line 14)
- RETURN in NamedVector.__add__ (line 15)
- FOR in NamedVector.__iadd__ (line 18)
- AUGMENTED_ASSIGNMENT in NamedVector.__iadd__ (line 19)
- RETURN in NamedVector.__iadd__ (line 21)
- AUGMENTED_ASSIGNMENT in NamedVector.__sub__ (line 27)
- RETURN in NamedVector.__sub__ (line 28)
- FOR in NamedVector.__isub__ (line 31)
- AUGMENTED_ASSIGNMENT in NamedVector.__isub__ (line 32)
- RETURN in NamedVector.__isub__ (line 34)

## Name references

- super in NamedVector.__init__ (line 10)
- NamedVector in NamedVector.__init__ (line 10)
- self in NamedVector.__init__ (line 10)
- default_factory in NamedVector.__init__ (line 10)
- args in NamedVector.__init__ (line 10)
- NamedVector in NamedVector.__add__ (line 13)
- self in NamedVector.__add__ (line 13)
- iteritems in NamedVector.__add__ (line 13)
- self in NamedVector.__add__ (line 13)
- other in NamedVector.__add__ (line 14)
- r in NamedVector.__add__ (line 15)
- iteritems in NamedVector.__iadd__ (line 18)
- other in NamedVector.__iadd__ (line 18)
- self in NamedVector.__iadd__ (line 19)
- k in NamedVector.__iadd__ (line 19)
- v in NamedVector.__iadd__ (line 19)
- self in NamedVector.__iadd__ (line 21)
- __add__ in NamedVector (line 23)
- NamedVector in NamedVector.__sub__ (line 26)
- self in NamedVector.__sub__ (line 26)
- iteritems in NamedVector.__sub__ (line 26)
- self in NamedVector.__sub__ (line 26)
- other in NamedVector.__sub__ (line 27)
- r in NamedVector.__sub__ (line 28)
- iteritems in NamedVector.__isub__ (line 31)
- other in NamedVector.__isub__ (line 31)
- self in NamedVector.__isub__ (line 32)
- k in NamedVector.__isub__ (line 32)
- v in NamedVector.__isub__ (line 32)
- self in NamedVector.__isub__ (line 34)
- __sub__ in NamedVector (line 36)
