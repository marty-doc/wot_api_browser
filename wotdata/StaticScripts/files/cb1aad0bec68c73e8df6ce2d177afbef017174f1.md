# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/SessionBattleStatsViewMeta.py
- Source type: loose
- Package: 
- SHA-1: 08419aeab22117f36b75fe5471983c58dbf5bf37
- Status: **SOURCE_PARSED**
- Module: SessionBattleStatsViewMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SessionBattleStatsViewMeta — class (line 4)
  - Bases: BaseDAAPIComponent
- SessionBattleStatsViewMeta.as_setDataS — method (line 6)
  - Arguments: self; data

## Imports and inheritance

- SessionBattleStatsViewMeta -> gui.Scaleform.framework.entities.BaseDAAPIComponent (IMPORTS, line 2)
- SessionBattleStatsViewMeta.SessionBattleStatsViewMeta -> BaseDAAPIComponent (INHERITS, line 4)

## Function and method calls

- SessionBattleStatsViewMeta.as_setDataS -> self._isDAAPIInited (line 7)
- SessionBattleStatsViewMeta.as_setDataS -> self.flashObject.as_setData (line 8)

## Attribute access

- self._isDAAPIInited [LOAD] (line 7)
- self.flashObject.as_setData [LOAD] (line 8)
- self.flashObject [LOAD] (line 8)

## Control flow and exception handling

- IF in SessionBattleStatsViewMeta.as_setDataS (line 7)
- RETURN in SessionBattleStatsViewMeta.as_setDataS (line 8)

## Name references

- self in SessionBattleStatsViewMeta.as_setDataS (line 7)
- self in SessionBattleStatsViewMeta.as_setDataS (line 8)
- data in SessionBattleStatsViewMeta.as_setDataS (line 8)
