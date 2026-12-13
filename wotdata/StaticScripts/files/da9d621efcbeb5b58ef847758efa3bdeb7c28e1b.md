# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/battle_results/progression/ho_pbs_quest_progress_model.py
- Source type: loose
- Package: 
- SHA-1: 557ee4ec0a62716d2ee4482a10146228986c4cc6
- Status: **SOURCE_PARSED**
- Module: ho_pbs_quest_progress_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- HoPbsQuestProgressModel — class (line 4)
  - Bases: ViewModel
- HoPbsQuestProgressModel.__slots__ — assignment (line 5)
- HoPbsQuestProgressModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=6); Num(n=0)
- HoPbsQuestProgressModel.getTotalProgress — method (line 10)
  - Arguments: self
- HoPbsQuestProgressModel.setTotalProgress — method (line 13)
  - Arguments: self; value
- HoPbsQuestProgressModel.getEarned — method (line 16)
  - Arguments: self
- HoPbsQuestProgressModel.setEarned — method (line 19)
  - Arguments: self; value
- HoPbsQuestProgressModel.getCurrentProgress — method (line 22)
  - Arguments: self
- HoPbsQuestProgressModel.setCurrentProgress — method (line 25)
  - Arguments: self; value
- HoPbsQuestProgressModel.getDescription — method (line 28)
  - Arguments: self
- HoPbsQuestProgressModel.setDescription — method (line 31)
  - Arguments: self; value
- HoPbsQuestProgressModel.getIconKey — method (line 34)
  - Arguments: self
- HoPbsQuestProgressModel.setIconKey — method (line 37)
  - Arguments: self; value
- HoPbsQuestProgressModel.getIsCumulative — method (line 40)
  - Arguments: self
- HoPbsQuestProgressModel.setIsCumulative — method (line 43)
  - Arguments: self; value
- HoPbsQuestProgressModel._initialize — method (line 46)
  - Arguments: self

## Imports and inheritance

- ho_pbs_quest_progress_model -> frameworks.wulf (IMPORTS, line 2)
- ho_pbs_quest_progress_model.HoPbsQuestProgressModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- HoPbsQuestProgressModel.__init__ -> super().__init__ (line 8)
- HoPbsQuestProgressModel.__init__ -> super (line 8)
- HoPbsQuestProgressModel.getTotalProgress -> self._getNumber (line 11)
- HoPbsQuestProgressModel.setTotalProgress -> self._setNumber (line 14)
- HoPbsQuestProgressModel.getEarned -> self._getNumber (line 17)
- HoPbsQuestProgressModel.setEarned -> self._setNumber (line 20)
- HoPbsQuestProgressModel.getCurrentProgress -> self._getNumber (line 23)
- HoPbsQuestProgressModel.setCurrentProgress -> self._setNumber (line 26)
- HoPbsQuestProgressModel.getDescription -> self._getString (line 29)
- HoPbsQuestProgressModel.setDescription -> self._setString (line 32)
- HoPbsQuestProgressModel.getIconKey -> self._getString (line 35)
- HoPbsQuestProgressModel.setIconKey -> self._setString (line 38)
- HoPbsQuestProgressModel.getIsCumulative -> self._getBool (line 41)
- HoPbsQuestProgressModel.setIsCumulative -> self._setBool (line 44)
- HoPbsQuestProgressModel._initialize -> super()._initialize (line 47)
- HoPbsQuestProgressModel._initialize -> super (line 47)
- HoPbsQuestProgressModel._initialize -> self._addNumberProperty (line 48)
- HoPbsQuestProgressModel._initialize -> self._addNumberProperty (line 49)
- HoPbsQuestProgressModel._initialize -> self._addNumberProperty (line 50)
- HoPbsQuestProgressModel._initialize -> self._addStringProperty (line 51)
- HoPbsQuestProgressModel._initialize -> self._addStringProperty (line 52)
- HoPbsQuestProgressModel._initialize -> self._addBoolProperty (line 53)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getNumber [LOAD] (line 11)
- self._setNumber [LOAD] (line 14)
- self._getNumber [LOAD] (line 17)
- self._setNumber [LOAD] (line 20)
- self._getNumber [LOAD] (line 23)
- self._setNumber [LOAD] (line 26)
- self._getString [LOAD] (line 29)
- self._setString [LOAD] (line 32)
- self._getString [LOAD] (line 35)
- self._setString [LOAD] (line 38)
- self._getBool [LOAD] (line 41)
- self._setBool [LOAD] (line 44)
- super()._initialize [LOAD] (line 47)
- self._addNumberProperty [LOAD] (line 48)
- self._addNumberProperty [LOAD] (line 49)
- self._addNumberProperty [LOAD] (line 50)
- self._addStringProperty [LOAD] (line 51)
- self._addStringProperty [LOAD] (line 52)
- self._addBoolProperty [LOAD] (line 53)

## Control flow and exception handling

- RETURN in HoPbsQuestProgressModel.getTotalProgress (line 11)
- RETURN in HoPbsQuestProgressModel.getEarned (line 17)
- RETURN in HoPbsQuestProgressModel.getCurrentProgress (line 23)
- RETURN in HoPbsQuestProgressModel.getDescription (line 29)
- RETURN in HoPbsQuestProgressModel.getIconKey (line 35)
- RETURN in HoPbsQuestProgressModel.getIsCumulative (line 41)

## Name references

- super in HoPbsQuestProgressModel.__init__ (line 8)
- HoPbsQuestProgressModel in HoPbsQuestProgressModel.__init__ (line 8)
- self in HoPbsQuestProgressModel.__init__ (line 8)
- properties in HoPbsQuestProgressModel.__init__ (line 8)
- commands in HoPbsQuestProgressModel.__init__ (line 8)
- self in HoPbsQuestProgressModel.getTotalProgress (line 11)
- self in HoPbsQuestProgressModel.setTotalProgress (line 14)
- value in HoPbsQuestProgressModel.setTotalProgress (line 14)
- self in HoPbsQuestProgressModel.getEarned (line 17)
- self in HoPbsQuestProgressModel.setEarned (line 20)
- value in HoPbsQuestProgressModel.setEarned (line 20)
- self in HoPbsQuestProgressModel.getCurrentProgress (line 23)
- self in HoPbsQuestProgressModel.setCurrentProgress (line 26)
- value in HoPbsQuestProgressModel.setCurrentProgress (line 26)
- self in HoPbsQuestProgressModel.getDescription (line 29)
- self in HoPbsQuestProgressModel.setDescription (line 32)
- value in HoPbsQuestProgressModel.setDescription (line 32)
- self in HoPbsQuestProgressModel.getIconKey (line 35)
- self in HoPbsQuestProgressModel.setIconKey (line 38)
- value in HoPbsQuestProgressModel.setIconKey (line 38)
- self in HoPbsQuestProgressModel.getIsCumulative (line 41)
- self in HoPbsQuestProgressModel.setIsCumulative (line 44)
- value in HoPbsQuestProgressModel.setIsCumulative (line 44)
- super in HoPbsQuestProgressModel._initialize (line 47)
- HoPbsQuestProgressModel in HoPbsQuestProgressModel._initialize (line 47)
- self in HoPbsQuestProgressModel._initialize (line 47)
- self in HoPbsQuestProgressModel._initialize (line 48)
- self in HoPbsQuestProgressModel._initialize (line 49)
- self in HoPbsQuestProgressModel._initialize (line 50)
- self in HoPbsQuestProgressModel._initialize (line 51)
- self in HoPbsQuestProgressModel._initialize (line 52)
- self in HoPbsQuestProgressModel._initialize (line 53)
- False in HoPbsQuestProgressModel._initialize (line 53)
