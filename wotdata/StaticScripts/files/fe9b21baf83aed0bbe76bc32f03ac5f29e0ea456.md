# Static script analysis

- Source: scripts/client/last_stand/gui/impl/gen/view_models/views/common/team_member_stats_model.py
- Source type: loose
- Package: 
- SHA-1: 182be1caa74dc18cfdd789c2ad9e2d5e68ea044e
- Status: **SOURCE_PARSED**
- Module: team_member_stats_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TeamMemberStatsModel — class (line 4)
  - Bases: ViewModel
- TeamMemberStatsModel.__slots__ — assignment (line 5)
- TeamMemberStatsModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=10); Num(n=0)
- TeamMemberStatsModel.getKills — method (line 10)
  - Arguments: self
- TeamMemberStatsModel.setKills — method (line 13)
  - Arguments: self; value
- TeamMemberStatsModel.getPlaceByKills — method (line 16)
  - Arguments: self
- TeamMemberStatsModel.setPlaceByKills — method (line 19)
  - Arguments: self; value
- TeamMemberStatsModel.getDamage — method (line 22)
  - Arguments: self
- TeamMemberStatsModel.setDamage — method (line 25)
  - Arguments: self; value
- TeamMemberStatsModel.getPlaceByDamage — method (line 28)
  - Arguments: self
- TeamMemberStatsModel.setPlaceByDamage — method (line 31)
  - Arguments: self; value
- TeamMemberStatsModel.getAssist — method (line 34)
  - Arguments: self
- TeamMemberStatsModel.setAssist — method (line 37)
  - Arguments: self; value
- TeamMemberStatsModel.getBlocked — method (line 40)
  - Arguments: self
- TeamMemberStatsModel.setBlocked — method (line 43)
  - Arguments: self; value
- TeamMemberStatsModel.getSouls — method (line 46)
  - Arguments: self
- TeamMemberStatsModel.setSouls — method (line 49)
  - Arguments: self; value
- TeamMemberStatsModel.getPlaceByMatter — method (line 52)
  - Arguments: self
- TeamMemberStatsModel.setPlaceByMatter — method (line 55)
  - Arguments: self; value
- TeamMemberStatsModel.getPlace — method (line 58)
  - Arguments: self
- TeamMemberStatsModel.setPlace — method (line 61)
  - Arguments: self; value
- TeamMemberStatsModel.getKeys — method (line 64)
  - Arguments: self
- TeamMemberStatsModel.setKeys — method (line 67)
  - Arguments: self; value
- TeamMemberStatsModel._initialize — method (line 70)
  - Arguments: self

## Imports and inheritance

- team_member_stats_model -> frameworks.wulf (IMPORTS, line 2)
- team_member_stats_model.TeamMemberStatsModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- TeamMemberStatsModel.__init__ -> super().__init__ (line 8)
- TeamMemberStatsModel.__init__ -> super (line 8)
- TeamMemberStatsModel.getKills -> self._getNumber (line 11)
- TeamMemberStatsModel.setKills -> self._setNumber (line 14)
- TeamMemberStatsModel.getPlaceByKills -> self._getNumber (line 17)
- TeamMemberStatsModel.setPlaceByKills -> self._setNumber (line 20)
- TeamMemberStatsModel.getDamage -> self._getNumber (line 23)
- TeamMemberStatsModel.setDamage -> self._setNumber (line 26)
- TeamMemberStatsModel.getPlaceByDamage -> self._getNumber (line 29)
- TeamMemberStatsModel.setPlaceByDamage -> self._setNumber (line 32)
- TeamMemberStatsModel.getAssist -> self._getNumber (line 35)
- TeamMemberStatsModel.setAssist -> self._setNumber (line 38)
- TeamMemberStatsModel.getBlocked -> self._getNumber (line 41)
- TeamMemberStatsModel.setBlocked -> self._setNumber (line 44)
- TeamMemberStatsModel.getSouls -> self._getNumber (line 47)
- TeamMemberStatsModel.setSouls -> self._setNumber (line 50)
- TeamMemberStatsModel.getPlaceByMatter -> self._getNumber (line 53)
- TeamMemberStatsModel.setPlaceByMatter -> self._setNumber (line 56)
- TeamMemberStatsModel.getPlace -> self._getNumber (line 59)
- TeamMemberStatsModel.setPlace -> self._setNumber (line 62)
- TeamMemberStatsModel.getKeys -> self._getNumber (line 65)
- TeamMemberStatsModel.setKeys -> self._setNumber (line 68)
- TeamMemberStatsModel._initialize -> super()._initialize (line 71)
- TeamMemberStatsModel._initialize -> super (line 71)
- TeamMemberStatsModel._initialize -> self._addNumberProperty (line 72)
- TeamMemberStatsModel._initialize -> self._addNumberProperty (line 73)
- TeamMemberStatsModel._initialize -> self._addNumberProperty (line 74)
- TeamMemberStatsModel._initialize -> self._addNumberProperty (line 75)
- TeamMemberStatsModel._initialize -> self._addNumberProperty (line 76)
- TeamMemberStatsModel._initialize -> self._addNumberProperty (line 77)
- TeamMemberStatsModel._initialize -> self._addNumberProperty (line 78)
- TeamMemberStatsModel._initialize -> self._addNumberProperty (line 79)
- TeamMemberStatsModel._initialize -> self._addNumberProperty (line 80)
- TeamMemberStatsModel._initialize -> self._addNumberProperty (line 81)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getNumber [LOAD] (line 11)
- self._setNumber [LOAD] (line 14)
- self._getNumber [LOAD] (line 17)
- self._setNumber [LOAD] (line 20)
- self._getNumber [LOAD] (line 23)
- self._setNumber [LOAD] (line 26)
- self._getNumber [LOAD] (line 29)
- self._setNumber [LOAD] (line 32)
- self._getNumber [LOAD] (line 35)
- self._setNumber [LOAD] (line 38)
- self._getNumber [LOAD] (line 41)
- self._setNumber [LOAD] (line 44)
- self._getNumber [LOAD] (line 47)
- self._setNumber [LOAD] (line 50)
- self._getNumber [LOAD] (line 53)
- self._setNumber [LOAD] (line 56)
- self._getNumber [LOAD] (line 59)
- self._setNumber [LOAD] (line 62)
- self._getNumber [LOAD] (line 65)
- self._setNumber [LOAD] (line 68)
- super()._initialize [LOAD] (line 71)
- self._addNumberProperty [LOAD] (line 72)
- self._addNumberProperty [LOAD] (line 73)
- self._addNumberProperty [LOAD] (line 74)
- self._addNumberProperty [LOAD] (line 75)
- self._addNumberProperty [LOAD] (line 76)
- self._addNumberProperty [LOAD] (line 77)
- self._addNumberProperty [LOAD] (line 78)
- self._addNumberProperty [LOAD] (line 79)
- self._addNumberProperty [LOAD] (line 80)
- self._addNumberProperty [LOAD] (line 81)

## Control flow and exception handling

- RETURN in TeamMemberStatsModel.getKills (line 11)
- RETURN in TeamMemberStatsModel.getPlaceByKills (line 17)
- RETURN in TeamMemberStatsModel.getDamage (line 23)
- RETURN in TeamMemberStatsModel.getPlaceByDamage (line 29)
- RETURN in TeamMemberStatsModel.getAssist (line 35)
- RETURN in TeamMemberStatsModel.getBlocked (line 41)
- RETURN in TeamMemberStatsModel.getSouls (line 47)
- RETURN in TeamMemberStatsModel.getPlaceByMatter (line 53)
- RETURN in TeamMemberStatsModel.getPlace (line 59)
- RETURN in TeamMemberStatsModel.getKeys (line 65)

## Name references

- super in TeamMemberStatsModel.__init__ (line 8)
- TeamMemberStatsModel in TeamMemberStatsModel.__init__ (line 8)
- self in TeamMemberStatsModel.__init__ (line 8)
- properties in TeamMemberStatsModel.__init__ (line 8)
- commands in TeamMemberStatsModel.__init__ (line 8)
- self in TeamMemberStatsModel.getKills (line 11)
- self in TeamMemberStatsModel.setKills (line 14)
- value in TeamMemberStatsModel.setKills (line 14)
- self in TeamMemberStatsModel.getPlaceByKills (line 17)
- self in TeamMemberStatsModel.setPlaceByKills (line 20)
- value in TeamMemberStatsModel.setPlaceByKills (line 20)
- self in TeamMemberStatsModel.getDamage (line 23)
- self in TeamMemberStatsModel.setDamage (line 26)
- value in TeamMemberStatsModel.setDamage (line 26)
- self in TeamMemberStatsModel.getPlaceByDamage (line 29)
- self in TeamMemberStatsModel.setPlaceByDamage (line 32)
- value in TeamMemberStatsModel.setPlaceByDamage (line 32)
- self in TeamMemberStatsModel.getAssist (line 35)
- self in TeamMemberStatsModel.setAssist (line 38)
- value in TeamMemberStatsModel.setAssist (line 38)
- self in TeamMemberStatsModel.getBlocked (line 41)
- self in TeamMemberStatsModel.setBlocked (line 44)
- value in TeamMemberStatsModel.setBlocked (line 44)
- self in TeamMemberStatsModel.getSouls (line 47)
- self in TeamMemberStatsModel.setSouls (line 50)
- value in TeamMemberStatsModel.setSouls (line 50)
- self in TeamMemberStatsModel.getPlaceByMatter (line 53)
- self in TeamMemberStatsModel.setPlaceByMatter (line 56)
- value in TeamMemberStatsModel.setPlaceByMatter (line 56)
- self in TeamMemberStatsModel.getPlace (line 59)
- self in TeamMemberStatsModel.setPlace (line 62)
- value in TeamMemberStatsModel.setPlace (line 62)
- self in TeamMemberStatsModel.getKeys (line 65)
- self in TeamMemberStatsModel.setKeys (line 68)
- value in TeamMemberStatsModel.setKeys (line 68)
- super in TeamMemberStatsModel._initialize (line 71)
- TeamMemberStatsModel in TeamMemberStatsModel._initialize (line 71)
- self in TeamMemberStatsModel._initialize (line 71)
- self in TeamMemberStatsModel._initialize (line 72)
- self in TeamMemberStatsModel._initialize (line 73)
- self in TeamMemberStatsModel._initialize (line 74)
- self in TeamMemberStatsModel._initialize (line 75)
- self in TeamMemberStatsModel._initialize (line 76)
- self in TeamMemberStatsModel._initialize (line 77)
- self in TeamMemberStatsModel._initialize (line 78)
- self in TeamMemberStatsModel._initialize (line 79)
- self in TeamMemberStatsModel._initialize (line 80)
- self in TeamMemberStatsModel._initialize (line 81)
