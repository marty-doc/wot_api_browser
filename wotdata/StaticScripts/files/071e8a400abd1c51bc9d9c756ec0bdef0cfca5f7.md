# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/SituationIndicatorsMeta.pyc
- Source type: loose
- Package: 
- SHA-1: 09edc38e1bbcf292d8e4bd9003a322209fcfb0c1
- Status: **BYTECODE_DECOMPILED**
- Module: SituationIndicatorsMeta

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SituationIndicatorsMeta — class (line 4)
  - Bases: BaseDAAPIComponent
- SituationIndicatorsMeta.as_setPerksS — method (line 6)
  - Arguments: self; items
- SituationIndicatorsMeta.as_updatePerkS — method (line 10)
  - Arguments: self; perkName; state; duration; lifeTime
- SituationIndicatorsMeta.as_setWeatherS — method (line 14)
  - Arguments: self; items
- SituationIndicatorsMeta.as_updateWeatherS — method (line 18)
  - Arguments: self; weatherName; state; toolTip
- SituationIndicatorsMeta.as_clearPanelS — method (line 22)
  - Arguments: self
- SituationIndicatorsMeta.as_replayPauseS — method (line 26)
  - Arguments: self; isPaused

## Imports and inheritance

- SituationIndicatorsMeta -> gui.Scaleform.framework.entities.BaseDAAPIComponent (IMPORTS, line 2)
- SituationIndicatorsMeta.SituationIndicatorsMeta -> BaseDAAPIComponent (INHERITS, line 4)

## Function and method calls

- SituationIndicatorsMeta.as_setPerksS -> self._isDAAPIInited (line 7)
- SituationIndicatorsMeta.as_setPerksS -> self.flashObject.as_setPerks (line 8)
- SituationIndicatorsMeta.as_updatePerkS -> self._isDAAPIInited (line 11)
- SituationIndicatorsMeta.as_updatePerkS -> self.flashObject.as_updatePerk (line 12)
- SituationIndicatorsMeta.as_setWeatherS -> self._isDAAPIInited (line 15)
- SituationIndicatorsMeta.as_setWeatherS -> self.flashObject.as_setWeather (line 16)
- SituationIndicatorsMeta.as_updateWeatherS -> self._isDAAPIInited (line 19)
- SituationIndicatorsMeta.as_updateWeatherS -> self.flashObject.as_updateWeather (line 20)
- SituationIndicatorsMeta.as_clearPanelS -> self._isDAAPIInited (line 23)
- SituationIndicatorsMeta.as_clearPanelS -> self.flashObject.as_clearPanel (line 24)
- SituationIndicatorsMeta.as_replayPauseS -> self._isDAAPIInited (line 27)
- SituationIndicatorsMeta.as_replayPauseS -> self.flashObject.as_replayPause (line 28)

## Attribute access

- self._isDAAPIInited [LOAD] (line 7)
- self.flashObject.as_setPerks [LOAD] (line 8)
- self.flashObject [LOAD] (line 8)
- self._isDAAPIInited [LOAD] (line 11)
- self.flashObject.as_updatePerk [LOAD] (line 12)
- self.flashObject [LOAD] (line 12)
- self._isDAAPIInited [LOAD] (line 15)
- self.flashObject.as_setWeather [LOAD] (line 16)
- self.flashObject [LOAD] (line 16)
- self._isDAAPIInited [LOAD] (line 19)
- self.flashObject.as_updateWeather [LOAD] (line 20)
- self.flashObject [LOAD] (line 20)
- self._isDAAPIInited [LOAD] (line 23)
- self.flashObject.as_clearPanel [LOAD] (line 24)
- self.flashObject [LOAD] (line 24)
- self._isDAAPIInited [LOAD] (line 27)
- self.flashObject.as_replayPause [LOAD] (line 28)
- self.flashObject [LOAD] (line 28)

## Control flow and exception handling

- IF in SituationIndicatorsMeta.as_setPerksS (line 7)
- RETURN in SituationIndicatorsMeta.as_setPerksS (line 8)
- IF in SituationIndicatorsMeta.as_updatePerkS (line 11)
- RETURN in SituationIndicatorsMeta.as_updatePerkS (line 12)
- IF in SituationIndicatorsMeta.as_setWeatherS (line 15)
- RETURN in SituationIndicatorsMeta.as_setWeatherS (line 16)
- IF in SituationIndicatorsMeta.as_updateWeatherS (line 19)
- RETURN in SituationIndicatorsMeta.as_updateWeatherS (line 20)
- IF in SituationIndicatorsMeta.as_clearPanelS (line 23)
- RETURN in SituationIndicatorsMeta.as_clearPanelS (line 24)
- IF in SituationIndicatorsMeta.as_replayPauseS (line 27)
- RETURN in SituationIndicatorsMeta.as_replayPauseS (line 28)

## Name references

- self in SituationIndicatorsMeta.as_setPerksS (line 7)
- self in SituationIndicatorsMeta.as_setPerksS (line 8)
- items in SituationIndicatorsMeta.as_setPerksS (line 8)
- self in SituationIndicatorsMeta.as_updatePerkS (line 11)
- self in SituationIndicatorsMeta.as_updatePerkS (line 12)
- perkName in SituationIndicatorsMeta.as_updatePerkS (line 12)
- state in SituationIndicatorsMeta.as_updatePerkS (line 12)
- duration in SituationIndicatorsMeta.as_updatePerkS (line 12)
- lifeTime in SituationIndicatorsMeta.as_updatePerkS (line 12)
- self in SituationIndicatorsMeta.as_setWeatherS (line 15)
- self in SituationIndicatorsMeta.as_setWeatherS (line 16)
- items in SituationIndicatorsMeta.as_setWeatherS (line 16)
- self in SituationIndicatorsMeta.as_updateWeatherS (line 19)
- self in SituationIndicatorsMeta.as_updateWeatherS (line 20)
- weatherName in SituationIndicatorsMeta.as_updateWeatherS (line 20)
- state in SituationIndicatorsMeta.as_updateWeatherS (line 20)
- toolTip in SituationIndicatorsMeta.as_updateWeatherS (line 20)
- self in SituationIndicatorsMeta.as_clearPanelS (line 23)
- self in SituationIndicatorsMeta.as_clearPanelS (line 24)
- self in SituationIndicatorsMeta.as_replayPauseS (line 27)
- self in SituationIndicatorsMeta.as_replayPauseS (line 28)
- isPaused in SituationIndicatorsMeta.as_replayPauseS (line 28)
