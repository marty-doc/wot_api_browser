# Static script analysis

- Source: scripts/common/dict2model/extensions/color.pyc
- Source type: loose
- Package: 
- SHA-1: 4c16a81de129678f178d6769b30378ce99a1e6cd
- Status: **BYTECODE_DECOMPILED**
- Module: color

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ColorModel — class (line 8)
  - Bases: models.Model
- ColorModel.__slots__ — assignment (line 9)
- ColorModel.__init__ — method (line 11)
  - Arguments: self; code; alpha
- ColorModel.red — property (line 19)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ColorModel.green — property (line 23)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ColorModel.blue — property (line 27)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ColorModel.toFloats — method (line 31)
  - Arguments: self
- ColorModel._reprArgs — method (line 34)
  - Arguments: self
- colorSchema — assignment (line 38)

## Imports and inheritance

- color -> __future__ (IMPORTS, line 2)
- color -> Math (IMPORTS, line 3)
- color -> dict2model (IMPORTS, line 4)
- color -> dict2model.fields (IMPORTS, line 5)
- color -> dict2model.schemas (IMPORTS, line 6)
- color.ColorModel -> models.Model (INHERITS, line 8)

## Function and method calls

- ColorModel.__init__ -> super().__init__ (line 12)
- ColorModel.__init__ -> super (line 12)
- ColorModel.__init__ -> int (line 15)
- ColorModel.__init__ -> int (line 16)
- ColorModel.__init__ -> int (line 17)
- ColorModel.toFloats -> Vector4 (line 32)
- ColorModel._reprArgs -> format (line 35)
- color -> Schema (line 38)
- color -> HexColorCode (line 38)
- color -> Float (line 39)
- color -> validate.Range (line 39)

## Attribute access

- super().__init__ [LOAD] (line 12)
- self.code [STORE] (line 13)
- self.alpha [STORE] (line 14)
- self.__red [STORE] (line 15)
- self.__green [STORE] (line 16)
- self.__blue [STORE] (line 17)
- self.__red [LOAD] (line 21)
- self.__green [LOAD] (line 25)
- self.__blue [LOAD] (line 29)
- self.__red [LOAD] (line 32)
- self.__green [LOAD] (line 32)
- self.__blue [LOAD] (line 32)
- self.alpha [LOAD] (line 32)
- format [LOAD] (line 35)
- self.code [LOAD] (line 35)
- self.alpha [LOAD] (line 35)
- validate.Range [LOAD] (line 39)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in ColorModel.__init__ (line 13)
- ATTRIBUTE_ASSIGNMENT in ColorModel.__init__ (line 14)
- ATTRIBUTE_ASSIGNMENT in ColorModel.__init__ (line 15)
- ATTRIBUTE_ASSIGNMENT in ColorModel.__init__ (line 16)
- ATTRIBUTE_ASSIGNMENT in ColorModel.__init__ (line 17)
- RETURN in ColorModel.red (line 21)
- RETURN in ColorModel.green (line 25)
- RETURN in ColorModel.blue (line 29)
- RETURN in ColorModel.toFloats (line 32)
- RETURN in ColorModel._reprArgs (line 35)

## Name references

- super in ColorModel.__init__ (line 12)
- ColorModel in ColorModel.__init__ (line 12)
- self in ColorModel.__init__ (line 12)
- self in ColorModel.__init__ (line 13)
- code in ColorModel.__init__ (line 13)
- self in ColorModel.__init__ (line 14)
- alpha in ColorModel.__init__ (line 14)
- self in ColorModel.__init__ (line 15)
- int in ColorModel.__init__ (line 15)
- code in ColorModel.__init__ (line 15)
- self in ColorModel.__init__ (line 16)
- int in ColorModel.__init__ (line 16)
- code in ColorModel.__init__ (line 16)
- self in ColorModel.__init__ (line 17)
- int in ColorModel.__init__ (line 17)
- code in ColorModel.__init__ (line 17)
- self in ColorModel.red (line 21)
- self in ColorModel.green (line 25)
- self in ColorModel.blue (line 29)
- Vector4 in ColorModel.toFloats (line 32)
- self in ColorModel.toFloats (line 32)
- self in ColorModel.toFloats (line 32)
- self in ColorModel.toFloats (line 32)
- self in ColorModel.toFloats (line 32)
- self in ColorModel._reprArgs (line 35)
- self in ColorModel._reprArgs (line 35)
- Schema in color (line 38)
- HexColorCode in color (line 38)
- Float in color (line 39)
- False in color (line 39)
- validate in color (line 39)
- ColorModel in color (line 39)
