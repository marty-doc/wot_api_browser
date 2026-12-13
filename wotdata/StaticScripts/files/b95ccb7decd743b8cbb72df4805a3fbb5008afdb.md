# Static script analysis

- Source: scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineMinimapMeta.py
- Source type: loose
- Package: 
- SHA-1: 78f38f76dcc613e67edfd1477c4f8cb856003b9a
- Status: **SOURCE_PARSED**
- Module: FrontlineMinimapMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FrontlineMinimapMeta — class (line 4)
  - Bases: MinimapComponent
- FrontlineMinimapMeta.onZoomModeChanged — method (line 6)
  - Arguments: self; change
- FrontlineMinimapMeta.as_setZoomModeS — method (line 9)
  - Arguments: self; mode; modeText
- FrontlineMinimapMeta.as_setMapDimensionsS — method (line 13)
  - Arguments: self; widthPx; heightPx
- FrontlineMinimapMeta.as_updateSectorStateStatsS — method (line 17)
  - Arguments: self; data
- FrontlineMinimapMeta.as_setMapShortcutKeyCodeS — method (line 21)
  - Arguments: self; value

## Imports and inheritance

- FrontlineMinimapMeta -> gui.Scaleform.daapi.view.battle.shared.minimap.component (IMPORTS, line 2)
- FrontlineMinimapMeta.FrontlineMinimapMeta -> MinimapComponent (INHERITS, line 4)

## Function and method calls

- FrontlineMinimapMeta.onZoomModeChanged -> self._printOverrideError (line 7)
- FrontlineMinimapMeta.as_setZoomModeS -> self._isDAAPIInited (line 10)
- FrontlineMinimapMeta.as_setZoomModeS -> self.flashObject.as_setZoomMode (line 11)
- FrontlineMinimapMeta.as_setMapDimensionsS -> self._isDAAPIInited (line 14)
- FrontlineMinimapMeta.as_setMapDimensionsS -> self.flashObject.as_setMapDimensions (line 15)
- FrontlineMinimapMeta.as_updateSectorStateStatsS -> self._isDAAPIInited (line 18)
- FrontlineMinimapMeta.as_updateSectorStateStatsS -> self.flashObject.as_updateSectorStateStats (line 19)
- FrontlineMinimapMeta.as_setMapShortcutKeyCodeS -> self._isDAAPIInited (line 22)
- FrontlineMinimapMeta.as_setMapShortcutKeyCodeS -> self.flashObject.as_setMapShortcutKeyCode (line 23)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._isDAAPIInited [LOAD] (line 10)
- self.flashObject.as_setZoomMode [LOAD] (line 11)
- self.flashObject [LOAD] (line 11)
- self._isDAAPIInited [LOAD] (line 14)
- self.flashObject.as_setMapDimensions [LOAD] (line 15)
- self.flashObject [LOAD] (line 15)
- self._isDAAPIInited [LOAD] (line 18)
- self.flashObject.as_updateSectorStateStats [LOAD] (line 19)
- self.flashObject [LOAD] (line 19)
- self._isDAAPIInited [LOAD] (line 22)
- self.flashObject.as_setMapShortcutKeyCode [LOAD] (line 23)
- self.flashObject [LOAD] (line 23)

## Control flow and exception handling

- IF in FrontlineMinimapMeta.as_setZoomModeS (line 10)
- RETURN in FrontlineMinimapMeta.as_setZoomModeS (line 11)
- IF in FrontlineMinimapMeta.as_setMapDimensionsS (line 14)
- RETURN in FrontlineMinimapMeta.as_setMapDimensionsS (line 15)
- IF in FrontlineMinimapMeta.as_updateSectorStateStatsS (line 18)
- RETURN in FrontlineMinimapMeta.as_updateSectorStateStatsS (line 19)
- IF in FrontlineMinimapMeta.as_setMapShortcutKeyCodeS (line 22)
- RETURN in FrontlineMinimapMeta.as_setMapShortcutKeyCodeS (line 23)

## Name references

- self in FrontlineMinimapMeta.onZoomModeChanged (line 7)
- self in FrontlineMinimapMeta.as_setZoomModeS (line 10)
- self in FrontlineMinimapMeta.as_setZoomModeS (line 11)
- mode in FrontlineMinimapMeta.as_setZoomModeS (line 11)
- modeText in FrontlineMinimapMeta.as_setZoomModeS (line 11)
- self in FrontlineMinimapMeta.as_setMapDimensionsS (line 14)
- self in FrontlineMinimapMeta.as_setMapDimensionsS (line 15)
- widthPx in FrontlineMinimapMeta.as_setMapDimensionsS (line 15)
- heightPx in FrontlineMinimapMeta.as_setMapDimensionsS (line 15)
- self in FrontlineMinimapMeta.as_updateSectorStateStatsS (line 18)
- self in FrontlineMinimapMeta.as_updateSectorStateStatsS (line 19)
- data in FrontlineMinimapMeta.as_updateSectorStateStatsS (line 19)
- self in FrontlineMinimapMeta.as_setMapShortcutKeyCodeS (line 22)
- self in FrontlineMinimapMeta.as_setMapShortcutKeyCodeS (line 23)
- value in FrontlineMinimapMeta.as_setMapShortcutKeyCodeS (line 23)
