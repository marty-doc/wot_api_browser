# Static script analysis

- Source: scripts/client/last_stand/gui/scaleform/daapi/view/meta/ObeliskMeta.py
- Source type: loose
- Package: 
- SHA-1: e8d2e8e7531f5b5eacb6dad564092b672eca788c
- Status: **SOURCE_PARSED**
- Module: ObeliskMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ObeliskMeta — class (line 4)
  - Bases: BaseDAAPIComponent
- ObeliskMeta.as_setStateS — method (line 6)
  - Arguments: self; state
- ObeliskMeta.as_setNameS — method (line 10)
  - Arguments: self; name

## Imports and inheritance

- ObeliskMeta -> gui.Scaleform.framework.entities.BaseDAAPIComponent (IMPORTS, line 2)
- ObeliskMeta.ObeliskMeta -> BaseDAAPIComponent (INHERITS, line 4)

## Function and method calls

- ObeliskMeta.as_setStateS -> self._isDAAPIInited (line 7)
- ObeliskMeta.as_setStateS -> self.flashObject.as_setState (line 8)
- ObeliskMeta.as_setNameS -> self._isDAAPIInited (line 11)
- ObeliskMeta.as_setNameS -> self.flashObject.as_setName (line 12)

## Attribute access

- self._isDAAPIInited [LOAD] (line 7)
- self.flashObject.as_setState [LOAD] (line 8)
- self.flashObject [LOAD] (line 8)
- self._isDAAPIInited [LOAD] (line 11)
- self.flashObject.as_setName [LOAD] (line 12)
- self.flashObject [LOAD] (line 12)

## Control flow and exception handling

- IF in ObeliskMeta.as_setStateS (line 7)
- RETURN in ObeliskMeta.as_setStateS (line 8)
- IF in ObeliskMeta.as_setNameS (line 11)
- RETURN in ObeliskMeta.as_setNameS (line 12)

## Name references

- self in ObeliskMeta.as_setStateS (line 7)
- self in ObeliskMeta.as_setStateS (line 8)
- state in ObeliskMeta.as_setStateS (line 8)
- self in ObeliskMeta.as_setNameS (line 11)
- self in ObeliskMeta.as_setNameS (line 12)
- name in ObeliskMeta.as_setNameS (line 12)
