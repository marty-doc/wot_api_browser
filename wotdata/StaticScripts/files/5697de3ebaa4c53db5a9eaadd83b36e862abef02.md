# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/RankedBattlesPageMeta.py
- Source type: loose
- Package: 
- SHA-1: 5a64d888a04cda426be5e40278c04ba2ca1aaec6
- Status: **SOURCE_PARSED**
- Module: RankedBattlesPageMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RankedBattlesPageMeta — class (line 4)
  - Bases: View
- RankedBattlesPageMeta.onClose — method (line 6)
  - Arguments: self
- RankedBattlesPageMeta.onPageChanged — method (line 9)
  - Arguments: self; viewId
- RankedBattlesPageMeta.as_setDataS — method (line 12)
  - Arguments: self; data
- RankedBattlesPageMeta.as_setHeaderDataS — method (line 16)
  - Arguments: self; data
- RankedBattlesPageMeta.as_setCountersS — method (line 20)
  - Arguments: self; countersData

## Imports and inheritance

- RankedBattlesPageMeta -> gui.Scaleform.framework.entities.View (IMPORTS, line 2)
- RankedBattlesPageMeta.RankedBattlesPageMeta -> View (INHERITS, line 4)

## Function and method calls

- RankedBattlesPageMeta.onClose -> self._printOverrideError (line 7)
- RankedBattlesPageMeta.onPageChanged -> self._printOverrideError (line 10)
- RankedBattlesPageMeta.as_setDataS -> self._isDAAPIInited (line 13)
- RankedBattlesPageMeta.as_setDataS -> self.flashObject.as_setData (line 14)
- RankedBattlesPageMeta.as_setHeaderDataS -> self._isDAAPIInited (line 17)
- RankedBattlesPageMeta.as_setHeaderDataS -> self.flashObject.as_setHeaderData (line 18)
- RankedBattlesPageMeta.as_setCountersS -> self._isDAAPIInited (line 21)
- RankedBattlesPageMeta.as_setCountersS -> self.flashObject.as_setCounters (line 22)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._printOverrideError [LOAD] (line 10)
- self._isDAAPIInited [LOAD] (line 13)
- self.flashObject.as_setData [LOAD] (line 14)
- self.flashObject [LOAD] (line 14)
- self._isDAAPIInited [LOAD] (line 17)
- self.flashObject.as_setHeaderData [LOAD] (line 18)
- self.flashObject [LOAD] (line 18)
- self._isDAAPIInited [LOAD] (line 21)
- self.flashObject.as_setCounters [LOAD] (line 22)
- self.flashObject [LOAD] (line 22)

## Control flow and exception handling

- IF in RankedBattlesPageMeta.as_setDataS (line 13)
- RETURN in RankedBattlesPageMeta.as_setDataS (line 14)
- IF in RankedBattlesPageMeta.as_setHeaderDataS (line 17)
- RETURN in RankedBattlesPageMeta.as_setHeaderDataS (line 18)
- IF in RankedBattlesPageMeta.as_setCountersS (line 21)
- RETURN in RankedBattlesPageMeta.as_setCountersS (line 22)

## Name references

- self in RankedBattlesPageMeta.onClose (line 7)
- self in RankedBattlesPageMeta.onPageChanged (line 10)
- self in RankedBattlesPageMeta.as_setDataS (line 13)
- self in RankedBattlesPageMeta.as_setDataS (line 14)
- data in RankedBattlesPageMeta.as_setDataS (line 14)
- self in RankedBattlesPageMeta.as_setHeaderDataS (line 17)
- self in RankedBattlesPageMeta.as_setHeaderDataS (line 18)
- data in RankedBattlesPageMeta.as_setHeaderDataS (line 18)
- self in RankedBattlesPageMeta.as_setCountersS (line 21)
- self in RankedBattlesPageMeta.as_setCountersS (line 22)
- countersData in RankedBattlesPageMeta.as_setCountersS (line 22)
