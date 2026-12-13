# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/BattleMattersViewMeta.py
- Source type: loose
- Package: 
- SHA-1: 62762179f6b3b9ef1ab27db189aebaf5f4a39863
- Status: **SOURCE_PARSED**
- Module: BattleMattersViewMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BattleMattersViewMeta — class (line 4)
  - Bases: MissionsViewBaseMeta
- BattleMattersViewMeta.as_showViewS — method (line 6)
  - Arguments: self
- BattleMattersViewMeta.as_hideViewS — method (line 10)
  - Arguments: self
- BattleMattersViewMeta.as_setPlaceIdS — method (line 14)
  - Arguments: self; placeId

## Imports and inheritance

- BattleMattersViewMeta -> gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta (IMPORTS, line 2)
- BattleMattersViewMeta.BattleMattersViewMeta -> MissionsViewBaseMeta (INHERITS, line 4)

## Function and method calls

- BattleMattersViewMeta.as_showViewS -> self._isDAAPIInited (line 7)
- BattleMattersViewMeta.as_showViewS -> self.flashObject.as_showView (line 8)
- BattleMattersViewMeta.as_hideViewS -> self._isDAAPIInited (line 11)
- BattleMattersViewMeta.as_hideViewS -> self.flashObject.as_hideView (line 12)
- BattleMattersViewMeta.as_setPlaceIdS -> self._isDAAPIInited (line 15)
- BattleMattersViewMeta.as_setPlaceIdS -> self.flashObject.as_setPlaceId (line 16)

## Attribute access

- self._isDAAPIInited [LOAD] (line 7)
- self.flashObject.as_showView [LOAD] (line 8)
- self.flashObject [LOAD] (line 8)
- self._isDAAPIInited [LOAD] (line 11)
- self.flashObject.as_hideView [LOAD] (line 12)
- self.flashObject [LOAD] (line 12)
- self._isDAAPIInited [LOAD] (line 15)
- self.flashObject.as_setPlaceId [LOAD] (line 16)
- self.flashObject [LOAD] (line 16)

## Control flow and exception handling

- IF in BattleMattersViewMeta.as_showViewS (line 7)
- RETURN in BattleMattersViewMeta.as_showViewS (line 8)
- IF in BattleMattersViewMeta.as_hideViewS (line 11)
- RETURN in BattleMattersViewMeta.as_hideViewS (line 12)
- IF in BattleMattersViewMeta.as_setPlaceIdS (line 15)
- RETURN in BattleMattersViewMeta.as_setPlaceIdS (line 16)

## Name references

- self in BattleMattersViewMeta.as_showViewS (line 7)
- self in BattleMattersViewMeta.as_showViewS (line 8)
- self in BattleMattersViewMeta.as_hideViewS (line 11)
- self in BattleMattersViewMeta.as_hideViewS (line 12)
- self in BattleMattersViewMeta.as_setPlaceIdS (line 15)
- self in BattleMattersViewMeta.as_setPlaceIdS (line 16)
- placeId in BattleMattersViewMeta.as_setPlaceIdS (line 16)
