# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/ProfileMeta.py
- Source type: loose
- Package: 
- SHA-1: ac373dbd4e49920febdfea432a2ba72a9ae82446
- Status: **SOURCE_PARSED**
- Module: ProfileMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ProfileMeta — class (line 4)
  - Bases: View
- ProfileMeta.onCloseProfile — method (line 6)
  - Arguments: self
- ProfileMeta.as_updateS — method (line 9)
  - Arguments: self; data

## Imports and inheritance

- ProfileMeta -> gui.Scaleform.framework.entities.View (IMPORTS, line 2)
- ProfileMeta.ProfileMeta -> View (INHERITS, line 4)

## Function and method calls

- ProfileMeta.onCloseProfile -> self._printOverrideError (line 7)
- ProfileMeta.as_updateS -> self._isDAAPIInited (line 10)
- ProfileMeta.as_updateS -> self.flashObject.as_update (line 11)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._isDAAPIInited [LOAD] (line 10)
- self.flashObject.as_update [LOAD] (line 11)
- self.flashObject [LOAD] (line 11)

## Control flow and exception handling

- IF in ProfileMeta.as_updateS (line 10)
- RETURN in ProfileMeta.as_updateS (line 11)

## Name references

- self in ProfileMeta.onCloseProfile (line 7)
- self in ProfileMeta.as_updateS (line 10)
- self in ProfileMeta.as_updateS (line 11)
- data in ProfileMeta.as_updateS (line 11)
