# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/WindowViewMeta.py
- Source type: loose
- Package: 
- SHA-1: b9bea872183f6a594f23989f4ff41bf3f422c8bf
- Status: **SOURCE_PARSED**
- Module: WindowViewMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- WindowViewMeta — class (line 4)
  - Bases: WrapperViewMeta
- WindowViewMeta.onWindowMinimize — method (line 6)
  - Arguments: self
- WindowViewMeta.onSourceLoaded — method (line 9)
  - Arguments: self
- WindowViewMeta.onTryClosing — method (line 12)
  - Arguments: self
- WindowViewMeta.as_getGeometryS — method (line 15)
  - Arguments: self
- WindowViewMeta.as_setGeometryS — method (line 19)
  - Arguments: self; x; y; width; height

## Imports and inheritance

- WindowViewMeta -> gui.Scaleform.daapi.view.meta.WrapperViewMeta (IMPORTS, line 2)
- WindowViewMeta.WindowViewMeta -> WrapperViewMeta (INHERITS, line 4)

## Function and method calls

- WindowViewMeta.onWindowMinimize -> self._printOverrideError (line 7)
- WindowViewMeta.onSourceLoaded -> self._printOverrideError (line 10)
- WindowViewMeta.onTryClosing -> self._printOverrideError (line 13)
- WindowViewMeta.as_getGeometryS -> self._isDAAPIInited (line 16)
- WindowViewMeta.as_getGeometryS -> self.flashObject.as_getGeometry (line 17)
- WindowViewMeta.as_setGeometryS -> self._isDAAPIInited (line 20)
- WindowViewMeta.as_setGeometryS -> self.flashObject.as_setGeometry (line 21)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._printOverrideError [LOAD] (line 10)
- self._printOverrideError [LOAD] (line 13)
- self._isDAAPIInited [LOAD] (line 16)
- self.flashObject.as_getGeometry [LOAD] (line 17)
- self.flashObject [LOAD] (line 17)
- self._isDAAPIInited [LOAD] (line 20)
- self.flashObject.as_setGeometry [LOAD] (line 21)
- self.flashObject [LOAD] (line 21)

## Control flow and exception handling

- IF in WindowViewMeta.as_getGeometryS (line 16)
- RETURN in WindowViewMeta.as_getGeometryS (line 17)
- IF in WindowViewMeta.as_setGeometryS (line 20)
- RETURN in WindowViewMeta.as_setGeometryS (line 21)

## Name references

- self in WindowViewMeta.onWindowMinimize (line 7)
- self in WindowViewMeta.onSourceLoaded (line 10)
- self in WindowViewMeta.onTryClosing (line 13)
- self in WindowViewMeta.as_getGeometryS (line 16)
- self in WindowViewMeta.as_getGeometryS (line 17)
- self in WindowViewMeta.as_setGeometryS (line 20)
- self in WindowViewMeta.as_setGeometryS (line 21)
- x in WindowViewMeta.as_setGeometryS (line 21)
- y in WindowViewMeta.as_setGeometryS (line 21)
- width in WindowViewMeta.as_setGeometryS (line 21)
- height in WindowViewMeta.as_setGeometryS (line 21)
