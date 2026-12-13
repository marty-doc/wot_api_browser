# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/SwitchPeripheryWindowMeta.pyc
- Source type: loose
- Package: 
- SHA-1: d104d19cc46b31e9eec9d4cc4ddf610df61a3f69
- Status: **BYTECODE_DECOMPILED**
- Module: SwitchPeripheryWindowMeta

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SwitchPeripheryWindowMeta — class (line 4)
  - Bases: SimpleWindowMeta
- SwitchPeripheryWindowMeta.requestForChange — method (line 6)
  - Arguments: self; id
- SwitchPeripheryWindowMeta.onDropDownOpened — method (line 9)
  - Arguments: self; opened
- SwitchPeripheryWindowMeta.as_setServerParamsS — method (line 12)
  - Arguments: self; label; showDropDown
- SwitchPeripheryWindowMeta.as_setSelectedIndexS — method (line 16)
  - Arguments: self; index
- SwitchPeripheryWindowMeta.as_getServersDPS — method (line 20)
  - Arguments: self

## Imports and inheritance

- SwitchPeripheryWindowMeta -> gui.Scaleform.daapi.view.meta.SimpleWindowMeta (IMPORTS, line 2)
- SwitchPeripheryWindowMeta.SwitchPeripheryWindowMeta -> SimpleWindowMeta (INHERITS, line 4)

## Function and method calls

- SwitchPeripheryWindowMeta.requestForChange -> self._printOverrideError (line 7)
- SwitchPeripheryWindowMeta.onDropDownOpened -> self._printOverrideError (line 10)
- SwitchPeripheryWindowMeta.as_setServerParamsS -> self._isDAAPIInited (line 13)
- SwitchPeripheryWindowMeta.as_setServerParamsS -> self.flashObject.as_setServerParams (line 14)
- SwitchPeripheryWindowMeta.as_setSelectedIndexS -> self._isDAAPIInited (line 17)
- SwitchPeripheryWindowMeta.as_setSelectedIndexS -> self.flashObject.as_setSelectedIndex (line 18)
- SwitchPeripheryWindowMeta.as_getServersDPS -> self._isDAAPIInited (line 21)
- SwitchPeripheryWindowMeta.as_getServersDPS -> self.flashObject.as_getServersDP (line 22)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._printOverrideError [LOAD] (line 10)
- self._isDAAPIInited [LOAD] (line 13)
- self.flashObject.as_setServerParams [LOAD] (line 14)
- self.flashObject [LOAD] (line 14)
- self._isDAAPIInited [LOAD] (line 17)
- self.flashObject.as_setSelectedIndex [LOAD] (line 18)
- self.flashObject [LOAD] (line 18)
- self._isDAAPIInited [LOAD] (line 21)
- self.flashObject.as_getServersDP [LOAD] (line 22)
- self.flashObject [LOAD] (line 22)

## Control flow and exception handling

- IF in SwitchPeripheryWindowMeta.as_setServerParamsS (line 13)
- RETURN in SwitchPeripheryWindowMeta.as_setServerParamsS (line 14)
- IF in SwitchPeripheryWindowMeta.as_setSelectedIndexS (line 17)
- RETURN in SwitchPeripheryWindowMeta.as_setSelectedIndexS (line 18)
- IF in SwitchPeripheryWindowMeta.as_getServersDPS (line 21)
- RETURN in SwitchPeripheryWindowMeta.as_getServersDPS (line 22)

## Name references

- self in SwitchPeripheryWindowMeta.requestForChange (line 7)
- self in SwitchPeripheryWindowMeta.onDropDownOpened (line 10)
- self in SwitchPeripheryWindowMeta.as_setServerParamsS (line 13)
- self in SwitchPeripheryWindowMeta.as_setServerParamsS (line 14)
- label in SwitchPeripheryWindowMeta.as_setServerParamsS (line 14)
- showDropDown in SwitchPeripheryWindowMeta.as_setServerParamsS (line 14)
- self in SwitchPeripheryWindowMeta.as_setSelectedIndexS (line 17)
- self in SwitchPeripheryWindowMeta.as_setSelectedIndexS (line 18)
- index in SwitchPeripheryWindowMeta.as_setSelectedIndexS (line 18)
- self in SwitchPeripheryWindowMeta.as_getServersDPS (line 21)
- self in SwitchPeripheryWindowMeta.as_getServersDPS (line 22)
