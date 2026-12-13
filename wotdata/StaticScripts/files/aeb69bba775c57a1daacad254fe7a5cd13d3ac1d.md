# Static script analysis

- Source: scripts/common/Lib/ctypes/_endian.pyc
- Source type: loose
- Package: 
- SHA-1: a2c20188016d4829b731b6143aabeb81baad4849
- Status: **BYTECODE_DECOMPILED**
- Module: _endian

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _array_type — assignment (line 4)
- _other_endian — function (line 6)
  - Arguments: typ
- _swapped_meta — class (line 16)
  - Bases: type()
- _swapped_meta.__setattr__ — method (line 18)
  - Arguments: self; attrname; value
- _swapped_meta.__setattr__.fields — assignment (line 20)
- _swapped_meta.__setattr__.name — assignment (line 22)
- _swapped_meta.__setattr__.typ — assignment (line 23)
- _swapped_meta.__setattr__.rest — assignment (line 24)
- _swapped_meta.__setattr__.value — assignment (line 27)
- _OTHER_ENDIAN — assignment (line 32)
- LittleEndianStructure — assignment (line 33)
- BigEndianStructure — class (line 35)
  - Bases: Structure
- BigEndianStructure.__metaclass__ — assignment (line 36)
- BigEndianStructure._swappedbytes_ — assignment (line 37)
- _OTHER_ENDIAN — assignment (line 41)
- BigEndianStructure — assignment (line 42)
- LittleEndianStructure — class (line 44)
  - Bases: Structure
- LittleEndianStructure.__metaclass__ — assignment (line 45)
- LittleEndianStructure._swappedbytes_ — assignment (line 46)

## Imports and inheritance

- _endian -> sys (IMPORTS, line 2)
- _endian -> ctypes (IMPORTS, line 3)
- _endian._swapped_meta -> type() (INHERITS, line 16)
- _endian.BigEndianStructure -> Structure (INHERITS, line 35)
- _endian.LittleEndianStructure -> Structure (INHERITS, line 44)

## Function and method calls

- _endian -> type (line 4)
- _other_endian -> hasattr (line 7)
- _other_endian -> getattr (line 8)
- _other_endian -> isinstance (line 9)
- _other_endian -> _other_endian (line 10)
- _other_endian -> issubclass (line 11)
- _other_endian -> TypeError (line 13)
- _swapped_meta.__setattr__ -> fields.append (line 25)
- _swapped_meta.__setattr__ -> _other_endian (line 25)
- _swapped_meta.__setattr__ -> super().__setattr__ (line 28)
- _swapped_meta.__setattr__ -> super (line 28)
- _endian -> RuntimeError (line 50)

## Attribute access

- typ._type_ [LOAD] (line 10)
- typ._length_ [LOAD] (line 10)
- fields.append [LOAD] (line 25)
- super().__setattr__ [LOAD] (line 28)
- sys.byteorder [LOAD] (line 31)
- sys.byteorder [LOAD] (line 40)

## Control flow and exception handling

- IF in _other_endian (line 7)
- RETURN in _other_endian (line 8)
- IF in _other_endian (line 9)
- RETURN in _other_endian (line 10)
- IF in _other_endian (line 11)
- RETURN in _other_endian (line 12)
- RAISE in _other_endian (line 13)
- IF in _swapped_meta.__setattr__ (line 19)
- FOR in _swapped_meta.__setattr__ (line 21)
- IF in _endian (line 31)
- IF in _endian (line 40)
- RAISE in _endian (line 50)

## Name references

- type in _endian (line 4)
- Array in _endian (line 4)
- hasattr in _other_endian (line 7)
- typ in _other_endian (line 7)
- _OTHER_ENDIAN in _other_endian (line 7)
- getattr in _other_endian (line 8)
- typ in _other_endian (line 8)
- _OTHER_ENDIAN in _other_endian (line 8)
- isinstance in _other_endian (line 9)
- typ in _other_endian (line 9)
- _array_type in _other_endian (line 9)
- _other_endian in _other_endian (line 10)
- typ in _other_endian (line 10)
- typ in _other_endian (line 10)
- issubclass in _other_endian (line 11)
- typ in _other_endian (line 11)
- Structure in _other_endian (line 11)
- typ in _other_endian (line 12)
- TypeError in _other_endian (line 13)
- typ in _other_endian (line 13)
- attrname in _swapped_meta.__setattr__ (line 19)
- value in _swapped_meta.__setattr__ (line 21)
- desc in _swapped_meta.__setattr__ (line 22)
- desc in _swapped_meta.__setattr__ (line 23)
- desc in _swapped_meta.__setattr__ (line 24)
- fields in _swapped_meta.__setattr__ (line 25)
- name in _swapped_meta.__setattr__ (line 25)
- _other_endian in _swapped_meta.__setattr__ (line 25)
- typ in _swapped_meta.__setattr__ (line 25)
- rest in _swapped_meta.__setattr__ (line 25)
- fields in _swapped_meta.__setattr__ (line 27)
- super in _swapped_meta.__setattr__ (line 28)
- _swapped_meta in _swapped_meta.__setattr__ (line 28)
- self in _swapped_meta.__setattr__ (line 28)
- attrname in _swapped_meta.__setattr__ (line 28)
- value in _swapped_meta.__setattr__ (line 28)
- sys in _endian (line 31)
- Structure in _endian (line 33)
- _swapped_meta in BigEndianStructure (line 36)
- None in BigEndianStructure (line 37)
- sys in _endian (line 40)
- Structure in _endian (line 42)
- _swapped_meta in LittleEndianStructure (line 45)
- None in LittleEndianStructure (line 46)
- RuntimeError in _endian (line 50)
