# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/battle/epic_random/page.py
- Source type: loose
- Package: 
- SHA-1: fa914604eaa679f98f55baa6ed30f11242b347de
- Status: **SOURCE_PARSED**
- Module: page

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _EPIC_RANDOM_CLASSICS_COMPONENTS — assignment (line 5)
- _EPIC_RANDOM_EXTENDED_COMPONENTS — assignment (line 6)
- EpicRandomPage — class (line 8)
  - Bases: ClassicPage
- EpicRandomPage.__init__ — method (line 10)
  - Arguments: self; components; external; fullStatsAlias
  - Defaults: Name(id='None', ctx=Load()); Name(id='None', ctx=Load()); Attribute(value=Name(id='BATTLE_VIEW_ALIASES', ctx=Load()), attr='FULL_STATS', ctx=Load())
- EpicRandomPage.__init__.components — assignment (line 12)
- EpicRandomPage._onBattleLoadingStart — method (line 16)
  - Arguments: self
- EpicRandomPage._onBattleLoadingFinish — method (line 21)
  - Arguments: self

## Imports and inheritance

- page -> __future__ (IMPORTS, line 2)
- page -> gui.Scaleform.daapi.view.battle.classic.page (IMPORTS, line 3)
- page -> gui.Scaleform.genConsts.BATTLE_VIEW_ALIASES (IMPORTS, line 4)
- page.EpicRandomPage -> ClassicPage (INHERITS, line 8)

## Function and method calls

- EpicRandomPage.__init__ -> super().__init__ (line 13)
- EpicRandomPage.__init__ -> super (line 13)
- EpicRandomPage._onBattleLoadingStart -> super()._onBattleLoadingStart (line 17)
- EpicRandomPage._onBattleLoadingStart -> super (line 17)
- EpicRandomPage._onBattleLoadingStart -> self.app.enterGuiControlMode (line 19)
- EpicRandomPage._onBattleLoadingFinish -> super()._onBattleLoadingFinish (line 22)
- EpicRandomPage._onBattleLoadingFinish -> super (line 22)
- EpicRandomPage._onBattleLoadingFinish -> self.app.leaveGuiControlMode (line 24)

## Attribute access

- self.sessionProvider.isReplayPlaying [LOAD] (line 12)
- self.sessionProvider [LOAD] (line 12)
- super().__init__ [LOAD] (line 13)
- super()._onBattleLoadingStart [LOAD] (line 17)
- self.sessionProvider.isReplayPlaying [LOAD] (line 18)
- self.sessionProvider [LOAD] (line 18)
- self.app.enterGuiControlMode [LOAD] (line 19)
- self.app [LOAD] (line 19)
- BATTLE_VIEW_ALIASES.BATTLE_LOADING [LOAD] (line 19)
- super()._onBattleLoadingFinish [LOAD] (line 22)
- self.sessionProvider.isReplayPlaying [LOAD] (line 23)
- self.sessionProvider [LOAD] (line 23)
- self.app.leaveGuiControlMode [LOAD] (line 24)
- self.app [LOAD] (line 24)
- BATTLE_VIEW_ALIASES.BATTLE_LOADING [LOAD] (line 24)

## Control flow and exception handling

- IF in EpicRandomPage.__init__ (line 11)
- RETURN in EpicRandomPage.__init__ (line 14)
- IF in EpicRandomPage._onBattleLoadingStart (line 18)
- IF in EpicRandomPage._onBattleLoadingFinish (line 23)

## Name references

- COMMON_CLASSIC_CONFIG in page (line 5)
- EXTENDED_CLASSIC_CONFIG in page (line 6)
- components in EpicRandomPage.__init__ (line 11)
- None in EpicRandomPage.__init__ (line 11)
- self in EpicRandomPage.__init__ (line 12)
- _EPIC_RANDOM_CLASSICS_COMPONENTS in EpicRandomPage.__init__ (line 12)
- _EPIC_RANDOM_EXTENDED_COMPONENTS in EpicRandomPage.__init__ (line 12)
- super in EpicRandomPage.__init__ (line 13)
- EpicRandomPage in EpicRandomPage.__init__ (line 13)
- self in EpicRandomPage.__init__ (line 13)
- components in EpicRandomPage.__init__ (line 13)
- external in EpicRandomPage.__init__ (line 13)
- fullStatsAlias in EpicRandomPage.__init__ (line 13)
- super in EpicRandomPage._onBattleLoadingStart (line 17)
- EpicRandomPage in EpicRandomPage._onBattleLoadingStart (line 17)
- self in EpicRandomPage._onBattleLoadingStart (line 17)
- self in EpicRandomPage._onBattleLoadingStart (line 18)
- self in EpicRandomPage._onBattleLoadingStart (line 19)
- BATTLE_VIEW_ALIASES in EpicRandomPage._onBattleLoadingStart (line 19)
- super in EpicRandomPage._onBattleLoadingFinish (line 22)
- EpicRandomPage in EpicRandomPage._onBattleLoadingFinish (line 22)
- self in EpicRandomPage._onBattleLoadingFinish (line 22)
- self in EpicRandomPage._onBattleLoadingFinish (line 23)
- self in EpicRandomPage._onBattleLoadingFinish (line 24)
- BATTLE_VIEW_ALIASES in EpicRandomPage._onBattleLoadingFinish (line 24)
