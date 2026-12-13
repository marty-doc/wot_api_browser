# Static script analysis

- Source: scripts/client/frontline/gui/bonus.py
- Source type: loose
- Package: 
- SHA-1: a1021e738ef1cbd76c6b030556fb19e85305ab38
- Status: **SOURCE_PARSED**
- Module: bonus

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FrontlineSkillBonus — class (line 9)
  - Bases: IntegralBonus
- FrontlineSkillBonus.__init__ — method (line 11)
  - Arguments: self; value; ctx
  - Defaults: Name(id='None', ctx=Load())
- isBonusesEqual — function (line 15)
  - Arguments: lhv; rhv
- mergeSelectable — function (line 25)
  - Arguments: frontlineLevel; startLvl; endLvl; bonuses; bonusesByLvl
- mergeSelectable.indexToCheck — assignment (line 26)
- mergeSelectable.level — assignment (line 34)
- mergeSelectable.mergedBonus — assignment (line 39)

## Imports and inheritance

- bonus -> __future__ (IMPORTS, line 2)
- bonus -> typing (IMPORTS, line 3)
- bonus -> epic_constants (IMPORTS, line 4)
- bonus -> gui.server_events.bonuses (IMPORTS, line 5)
- bonus -> gui.server_events.bonuses (IMPORTS, line 7)
- bonus.FrontlineSkillBonus -> IntegralBonus (INHERITS, line 9)

## Function and method calls

- FrontlineSkillBonus.__init__ -> super().__init__ (line 12)
- FrontlineSkillBonus.__init__ -> super (line 12)
- isBonusesEqual -> len (line 16)
- isBonusesEqual -> len (line 16)
- isBonusesEqual -> enumerate (line 18)
- isBonusesEqual -> bonus.isEqual (line 19)
- mergeSelectable -> enumerate (line 27)
- mergeSelectable -> bonus.getName (line 28)
- mergeSelectable -> bonus.isReceived (line 29)
- mergeSelectable -> indexToCheck.append (line 30)
- mergeSelectable -> bonuses.updateContext (line 32)
- mergeSelectable -> bonuses.updateContext (line 41)
- mergeSelectable -> indexToCheck.remove (line 42)
- mergeSelectable -> mergedBonus.getName (line 43)
- mergeSelectable -> mergedBonus.isReceived (line 43)
- mergeSelectable -> bonuses.updateContext (line 44)
- mergeSelectable -> indexToCheck.remove (line 45)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 6)
- super().__init__ [LOAD] (line 12)
- bonus.isEqual [LOAD] (line 19)
- bonus.getName [LOAD] (line 28)
- bonus.isReceived [LOAD] (line 29)
- indexToCheck.append [LOAD] (line 30)
- bonuses.updateContext [LOAD] (line 32)
- bonuses.updateContext [LOAD] (line 41)
- indexToCheck.remove [LOAD] (line 42)
- mergedBonus.getName [LOAD] (line 43)
- mergedBonus.isReceived [LOAD] (line 43)
- bonuses.updateContext [LOAD] (line 44)
- indexToCheck.remove [LOAD] (line 45)

## Control flow and exception handling

- IF in bonus (line 6)
- IF in isBonusesEqual (line 16)
- RETURN in isBonusesEqual (line 17)
- FOR in isBonusesEqual (line 18)
- IF in isBonusesEqual (line 19)
- RETURN in isBonusesEqual (line 20)
- RETURN in isBonusesEqual (line 22)
- FOR in mergeSelectable (line 27)
- IF in mergeSelectable (line 28)
- IF in mergeSelectable (line 29)
- IF in mergeSelectable (line 31)
- IF in mergeSelectable (line 35)
- RETURN in mergeSelectable (line 36)
- WHILE in mergeSelectable (line 37)
- FOR in mergeSelectable (line 38)
- IF in mergeSelectable (line 40)
- IF in mergeSelectable (line 43)
- AUGMENTED_ASSIGNMENT in mergeSelectable (line 47)

## Name references

- typing in bonus (line 6)
- super in FrontlineSkillBonus.__init__ (line 12)
- FrontlineSkillBonus in FrontlineSkillBonus.__init__ (line 12)
- self in FrontlineSkillBonus.__init__ (line 12)
- EPIC_SKILL_TOKEN_NAME in FrontlineSkillBonus.__init__ (line 12)
- value in FrontlineSkillBonus.__init__ (line 12)
- ctx in FrontlineSkillBonus.__init__ (line 12)
- len in isBonusesEqual (line 16)
- lhv in isBonusesEqual (line 16)
- len in isBonusesEqual (line 16)
- rhv in isBonusesEqual (line 16)
- False in isBonusesEqual (line 17)
- enumerate in isBonusesEqual (line 18)
- lhv in isBonusesEqual (line 18)
- bonus in isBonusesEqual (line 19)
- rhv in isBonusesEqual (line 19)
- index in isBonusesEqual (line 19)
- False in isBonusesEqual (line 20)
- True in isBonusesEqual (line 22)
- enumerate in mergeSelectable (line 27)
- bonuses in mergeSelectable (line 27)
- bonus in mergeSelectable (line 28)
- EPIC_SELECT_BONUS_NAME in mergeSelectable (line 28)
- bonus in mergeSelectable (line 29)
- indexToCheck in mergeSelectable (line 30)
- idx in mergeSelectable (line 30)
- frontlineLevel in mergeSelectable (line 31)
- startLvl in mergeSelectable (line 31)
- bonuses in mergeSelectable (line 32)
- idx in mergeSelectable (line 32)
- True in mergeSelectable (line 32)
- startLvl in mergeSelectable (line 34)
- indexToCheck in mergeSelectable (line 35)
- level in mergeSelectable (line 37)
- endLvl in mergeSelectable (line 37)
- indexToCheck in mergeSelectable (line 38)
- bonusesByLvl in mergeSelectable (line 39)
- level in mergeSelectable (line 39)
- idx in mergeSelectable (line 39)
- level in mergeSelectable (line 40)
- frontlineLevel in mergeSelectable (line 40)
- bonuses in mergeSelectable (line 41)
- idx in mergeSelectable (line 41)
- False in mergeSelectable (line 41)
- indexToCheck in mergeSelectable (line 42)
- idx in mergeSelectable (line 42)
- mergedBonus in mergeSelectable (line 43)
- EPIC_SELECT_BONUS_NAME in mergeSelectable (line 43)
- mergedBonus in mergeSelectable (line 43)
- bonuses in mergeSelectable (line 44)
- idx in mergeSelectable (line 44)
- True in mergeSelectable (line 44)
- indexToCheck in mergeSelectable (line 45)
- idx in mergeSelectable (line 45)
