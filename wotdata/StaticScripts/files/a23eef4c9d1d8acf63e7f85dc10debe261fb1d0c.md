# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionOperationsMeta.pyc
- Source type: loose
- Package: 
- SHA-1: 4d700c7b29fa2a59c3bc50daec3d21ec6e64bf1c
- Status: **BYTECODE_DECOMPILED**
- Module: PersonalMissionOperationsMeta

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PersonalMissionOperationsMeta — class (line 4)
  - Bases: View
- PersonalMissionOperationsMeta.closeView — method (line 6)
  - Arguments: self
- PersonalMissionOperationsMeta.onOperationClick — method (line 9)
  - Arguments: self; pmType; operationID
- PersonalMissionOperationsMeta.showInfo — method (line 12)
  - Arguments: self
- PersonalMissionOperationsMeta.as_setOperationsS — method (line 15)
  - Arguments: self; operations
- PersonalMissionOperationsMeta.as_setTitleS — method (line 19)
  - Arguments: self; titleVO

## Imports and inheritance

- PersonalMissionOperationsMeta -> gui.Scaleform.framework.entities.View (IMPORTS, line 2)
- PersonalMissionOperationsMeta.PersonalMissionOperationsMeta -> View (INHERITS, line 4)

## Function and method calls

- PersonalMissionOperationsMeta.closeView -> self._printOverrideError (line 7)
- PersonalMissionOperationsMeta.onOperationClick -> self._printOverrideError (line 10)
- PersonalMissionOperationsMeta.showInfo -> self._printOverrideError (line 13)
- PersonalMissionOperationsMeta.as_setOperationsS -> self._isDAAPIInited (line 16)
- PersonalMissionOperationsMeta.as_setOperationsS -> self.flashObject.as_setOperations (line 17)
- PersonalMissionOperationsMeta.as_setTitleS -> self._isDAAPIInited (line 20)
- PersonalMissionOperationsMeta.as_setTitleS -> self.flashObject.as_setTitle (line 21)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._printOverrideError [LOAD] (line 10)
- self._printOverrideError [LOAD] (line 13)
- self._isDAAPIInited [LOAD] (line 16)
- self.flashObject.as_setOperations [LOAD] (line 17)
- self.flashObject [LOAD] (line 17)
- self._isDAAPIInited [LOAD] (line 20)
- self.flashObject.as_setTitle [LOAD] (line 21)
- self.flashObject [LOAD] (line 21)

## Control flow and exception handling

- IF in PersonalMissionOperationsMeta.as_setOperationsS (line 16)
- RETURN in PersonalMissionOperationsMeta.as_setOperationsS (line 17)
- IF in PersonalMissionOperationsMeta.as_setTitleS (line 20)
- RETURN in PersonalMissionOperationsMeta.as_setTitleS (line 21)

## Name references

- self in PersonalMissionOperationsMeta.closeView (line 7)
- self in PersonalMissionOperationsMeta.onOperationClick (line 10)
- self in PersonalMissionOperationsMeta.showInfo (line 13)
- self in PersonalMissionOperationsMeta.as_setOperationsS (line 16)
- self in PersonalMissionOperationsMeta.as_setOperationsS (line 17)
- operations in PersonalMissionOperationsMeta.as_setOperationsS (line 17)
- self in PersonalMissionOperationsMeta.as_setTitleS (line 20)
- self in PersonalMissionOperationsMeta.as_setTitleS (line 21)
- titleVO in PersonalMissionOperationsMeta.as_setTitleS (line 21)
