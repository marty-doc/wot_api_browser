# Static script analysis

- Source: scripts/client/helpers/EntityExtra.pyc
- Source type: loose
- Package: 
- SHA-1: 5f668bf969dd6ac8ccf46947eae57c43614f725c
- Status: **BYTECODE_DECOMPILED**
- Module: EntityExtra

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- EntityExtra — class (line 6)
  - Bases: object
- EntityExtra.__slots__ — assignment (line 7)
- EntityExtra.__init__ — method (line 9)
  - Arguments: self; name; index; containerName; dataSection
- EntityExtra.prerequisites — method (line 14)
  - Arguments: self
- EntityExtra.startFor — method (line 17)
  - Arguments: self; entity; args
  - Defaults: Name(id='None', ctx=Load())
- EntityExtra.startFor.d — assignment (line 20)
- EntityExtra.stopFor — method (line 37)
  - Arguments: self; entity
- EntityExtra.stopFor.data — assignment (line 38)
- EntityExtra.stop — method (line 50)
  - Arguments: self; data
- EntityExtra.updateFor — method (line 63)
  - Arguments: self; entity; args
- EntityExtra.updateFor.data — assignment (line 64)
- EntityExtra.isRunningFor — method (line 71)
  - Arguments: self; entity
- EntityExtra._readConfig — method (line 74)
  - Arguments: self; dataSection; containerName
- EntityExtra._start — method (line 77)
  - Arguments: self; data; args
- EntityExtra._update — method (line 80)
  - Arguments: self; data; args
- EntityExtra._cleanup — method (line 83)
  - Arguments: self; data
- EntityExtra._raiseWrongConfig — method (line 86)
  - Arguments: self; paramName; containerName
- EntityExtra._newData — method (line 89)
  - Arguments: self; entity

## Imports and inheritance

- EntityExtra -> __future__ (IMPORTS, line 2)
- EntityExtra -> soft_exception (IMPORTS, line 3)
- EntityExtra -> debug_utils (IMPORTS, line 4)
- EntityExtra.EntityExtra -> object (INHERITS, line 6)

## Function and method calls

- EntityExtra.__init__ -> self._readConfig (line 12)
- EntityExtra.startFor -> entity.extras.has_key (line 18)
- EntityExtra.startFor -> SoftException (line 19)
- EntityExtra.startFor -> self._newData (line 20)
- EntityExtra.startFor -> self._start (line 23)
- EntityExtra.startFor -> self._cleanup (line 28)
- EntityExtra.startFor -> LOG_CURRENT_EXCEPTION (line 30)
- EntityExtra.stopFor -> entity.extras.pop (line 38)
- EntityExtra.stopFor -> self._cleanup (line 43)
- EntityExtra.stopFor -> LOG_CURRENT_EXCEPTION (line 45)
- EntityExtra.stop -> self._cleanup (line 56)
- EntityExtra.stop -> LOG_CURRENT_EXCEPTION (line 58)
- EntityExtra.updateFor -> entity.extras.get (line 64)
- EntityExtra.updateFor -> self._update (line 68)
- EntityExtra._start -> self.stop (line 78)
- EntityExtra._raiseWrongConfig -> SoftException (line 87)

## Attribute access

- self.name [STORE] (line 10)
- self.index [STORE] (line 11)
- self._readConfig [LOAD] (line 12)
- entity.extras.has_key [LOAD] (line 18)
- entity.extras [LOAD] (line 18)
- self.index [LOAD] (line 18)
- self.name [LOAD] (line 19)
- self._newData [LOAD] (line 20)
- entity.extras [LOAD] (line 21)
- self.index [LOAD] (line 21)
- self._start [LOAD] (line 23)
- entity.extras [LOAD] (line 26)
- self.index [LOAD] (line 26)
- self._cleanup [LOAD] (line 28)
- entity.extras.pop [LOAD] (line 38)
- entity.extras [LOAD] (line 38)
- self.index [LOAD] (line 38)
- self._cleanup [LOAD] (line 43)
- data.extras [LOAD] (line 55)
- self.index [LOAD] (line 55)
- self._cleanup [LOAD] (line 56)
- entity.extras.get [LOAD] (line 64)
- entity.extras [LOAD] (line 64)
- self.index [LOAD] (line 64)
- self._update [LOAD] (line 68)
- self.index [LOAD] (line 72)
- entity.extras [LOAD] (line 72)
- self.stop [LOAD] (line 78)
- self.name [LOAD] (line 87)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in EntityExtra.__init__ (line 10)
- ATTRIBUTE_ASSIGNMENT in EntityExtra.__init__ (line 11)
- RETURN in EntityExtra.prerequisites (line 15)
- IF in EntityExtra.startFor (line 18)
- RAISE in EntityExtra.startFor (line 19)
- TRY_EXCEPT in EntityExtra.startFor (line 22)
- EXCEPT in EntityExtra.startFor (line 24)
- IF in EntityExtra.startFor (line 25)
- DELETE in EntityExtra.startFor (line 26)
- TRY_EXCEPT in EntityExtra.startFor (line 27)
- EXCEPT in EntityExtra.startFor (line 29)
- RAISE in EntityExtra.startFor (line 33)
- RETURN in EntityExtra.startFor (line 35)
- IF in EntityExtra.stopFor (line 39)
- RETURN in EntityExtra.stopFor (line 40)
- TRY_EXCEPT in EntityExtra.stopFor (line 42)
- EXCEPT in EntityExtra.stopFor (line 44)
- RETURN in EntityExtra.stopFor (line 48)
- IF in EntityExtra.stop (line 51)
- RETURN in EntityExtra.stop (line 52)
- TRY_EXCEPT in EntityExtra.stop (line 54)
- DELETE in EntityExtra.stop (line 55)
- EXCEPT in EntityExtra.stop (line 57)
- RETURN in EntityExtra.stop (line 61)
- IF in EntityExtra.updateFor (line 65)
- RETURN in EntityExtra.updateFor (line 66)
- RETURN in EntityExtra.updateFor (line 69)
- RETURN in EntityExtra.isRunningFor (line 72)
- RAISE in EntityExtra._raiseWrongConfig (line 87)
- RETURN in EntityExtra._newData (line 90)

## Name references

- self in EntityExtra.__init__ (line 10)
- name in EntityExtra.__init__ (line 10)
- self in EntityExtra.__init__ (line 11)
- index in EntityExtra.__init__ (line 11)
- self in EntityExtra.__init__ (line 12)
- dataSection in EntityExtra.__init__ (line 12)
- containerName in EntityExtra.__init__ (line 12)
- entity in EntityExtra.startFor (line 18)
- self in EntityExtra.startFor (line 18)
- SoftException in EntityExtra.startFor (line 19)
- self in EntityExtra.startFor (line 19)
- self in EntityExtra.startFor (line 20)
- entity in EntityExtra.startFor (line 20)
- entity in EntityExtra.startFor (line 21)
- self in EntityExtra.startFor (line 21)
- d in EntityExtra.startFor (line 21)
- self in EntityExtra.startFor (line 23)
- d in EntityExtra.startFor (line 23)
- args in EntityExtra.startFor (line 23)
- Exception in EntityExtra.startFor (line 24)
- d in EntityExtra.startFor (line 25)
- None in EntityExtra.startFor (line 25)
- entity in EntityExtra.startFor (line 26)
- self in EntityExtra.startFor (line 26)
- self in EntityExtra.startFor (line 28)
- d in EntityExtra.startFor (line 28)
- Exception in EntityExtra.startFor (line 29)
- LOG_CURRENT_EXCEPTION in EntityExtra.startFor (line 30)
- d in EntityExtra.startFor (line 32)
- None in EntityExtra.startFor (line 32)
- entity in EntityExtra.stopFor (line 38)
- self in EntityExtra.stopFor (line 38)
- None in EntityExtra.stopFor (line 38)
- data in EntityExtra.stopFor (line 39)
- None in EntityExtra.stopFor (line 39)
- False in EntityExtra.stopFor (line 40)
- self in EntityExtra.stopFor (line 43)
- data in EntityExtra.stopFor (line 43)
- Exception in EntityExtra.stopFor (line 44)
- LOG_CURRENT_EXCEPTION in EntityExtra.stopFor (line 45)
- data in EntityExtra.stopFor (line 47)
- None in EntityExtra.stopFor (line 47)
- True in EntityExtra.stopFor (line 48)
- data in EntityExtra.stop (line 51)
- None in EntityExtra.stop (line 51)
- data in EntityExtra.stop (line 55)
- self in EntityExtra.stop (line 55)
- self in EntityExtra.stop (line 56)
- data in EntityExtra.stop (line 56)
- Exception in EntityExtra.stop (line 57)
- LOG_CURRENT_EXCEPTION in EntityExtra.stop (line 58)
- data in EntityExtra.stop (line 60)
- None in EntityExtra.stop (line 60)
- entity in EntityExtra.updateFor (line 64)
- self in EntityExtra.updateFor (line 64)
- data in EntityExtra.updateFor (line 65)
- None in EntityExtra.updateFor (line 65)
- False in EntityExtra.updateFor (line 66)
- self in EntityExtra.updateFor (line 68)
- data in EntityExtra.updateFor (line 68)
- args in EntityExtra.updateFor (line 68)
- True in EntityExtra.updateFor (line 69)
- self in EntityExtra.isRunningFor (line 72)
- entity in EntityExtra.isRunningFor (line 72)
- self in EntityExtra._start (line 78)
- data in EntityExtra._start (line 78)
- SoftException in EntityExtra._raiseWrongConfig (line 87)
- paramName in EntityExtra._raiseWrongConfig (line 87)
- self in EntityExtra._raiseWrongConfig (line 87)
- containerName in EntityExtra._raiseWrongConfig (line 87)
- self in EntityExtra._newData (line 90)
- entity in EntityExtra._newData (line 91)
