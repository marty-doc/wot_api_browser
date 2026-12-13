# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/widget_quest_model.py
- Source type: loose
- Package: 
- SHA-1: e58c4c483bf2c6a3f23738144ca5dd5fe9e2009d
- Status: **SOURCE_PARSED**
- Module: widget_quest_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- WidgetQuestModel — class (line 6)
  - Bases: BaseQuestModel
- WidgetQuestModel.__slots__ — assignment (line 7)
- WidgetQuestModel.__init__ — method (line 9)
  - Arguments: self; properties; commands
  - Defaults: Num(n=15); Num(n=0)
- WidgetQuestModel.getCountdown — method (line 12)
  - Arguments: self
- WidgetQuestModel.setCountdown — method (line 15)
  - Arguments: self; value
- WidgetQuestModel.getMissionType — method (line 18)
  - Arguments: self
- WidgetQuestModel.setMissionType — method (line 21)
  - Arguments: self; value
- WidgetQuestModel.getBonuses — method (line 24)
  - Arguments: self
- WidgetQuestModel.setBonuses — method (line 27)
  - Arguments: self; value
- WidgetQuestModel.getBonusesType — staticmethod (line 30)
  - Decorators: Name(id='staticmethod', ctx=Load())
- WidgetQuestModel.getCommonConditionId — method (line 34)
  - Arguments: self
- WidgetQuestModel.setCommonConditionId — method (line 37)
  - Arguments: self; value
- WidgetQuestModel.getSpecialConditionIds — method (line 40)
  - Arguments: self
- WidgetQuestModel.setSpecialConditionIds — method (line 43)
  - Arguments: self; value
- WidgetQuestModel.getSpecialConditionIdsType — staticmethod (line 46)
  - Decorators: Name(id='staticmethod', ctx=Load())
- WidgetQuestModel._initialize — method (line 50)
  - Arguments: self

## Imports and inheritance

- widget_quest_model -> frameworks.wulf (IMPORTS, line 2)
- widget_quest_model -> gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model (IMPORTS, line 3)
- widget_quest_model -> gui.impl.gen.view_models.views.lobby.user_missions.widget.bonus_model (IMPORTS, line 4)
- widget_quest_model.WidgetQuestModel -> BaseQuestModel (INHERITS, line 6)

## Function and method calls

- WidgetQuestModel.__init__ -> super().__init__ (line 10)
- WidgetQuestModel.__init__ -> super (line 10)
- WidgetQuestModel.getCountdown -> self._getNumber (line 13)
- WidgetQuestModel.setCountdown -> self._setNumber (line 16)
- WidgetQuestModel.getMissionType -> self._getString (line 19)
- WidgetQuestModel.setMissionType -> self._setString (line 22)
- WidgetQuestModel.getBonuses -> self._getArray (line 25)
- WidgetQuestModel.setBonuses -> self._setArray (line 28)
- WidgetQuestModel.getCommonConditionId -> self._getNumber (line 35)
- WidgetQuestModel.setCommonConditionId -> self._setNumber (line 38)
- WidgetQuestModel.getSpecialConditionIds -> self._getArray (line 41)
- WidgetQuestModel.setSpecialConditionIds -> self._setArray (line 44)
- WidgetQuestModel._initialize -> super()._initialize (line 51)
- WidgetQuestModel._initialize -> super (line 51)
- WidgetQuestModel._initialize -> self._addNumberProperty (line 52)
- WidgetQuestModel._initialize -> self._addStringProperty (line 53)
- WidgetQuestModel._initialize -> self._addArrayProperty (line 54)
- WidgetQuestModel._initialize -> Array (line 54)
- WidgetQuestModel._initialize -> self._addNumberProperty (line 55)
- WidgetQuestModel._initialize -> self._addArrayProperty (line 56)
- WidgetQuestModel._initialize -> Array (line 56)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self._getNumber [LOAD] (line 13)
- self._setNumber [LOAD] (line 16)
- self._getString [LOAD] (line 19)
- self._setString [LOAD] (line 22)
- self._getArray [LOAD] (line 25)
- self._setArray [LOAD] (line 28)
- self._getNumber [LOAD] (line 35)
- self._setNumber [LOAD] (line 38)
- self._getArray [LOAD] (line 41)
- self._setArray [LOAD] (line 44)
- super()._initialize [LOAD] (line 51)
- self._addNumberProperty [LOAD] (line 52)
- self._addStringProperty [LOAD] (line 53)
- self._addArrayProperty [LOAD] (line 54)
- self._addNumberProperty [LOAD] (line 55)
- self._addArrayProperty [LOAD] (line 56)

## Control flow and exception handling

- RETURN in WidgetQuestModel.getCountdown (line 13)
- RETURN in WidgetQuestModel.getMissionType (line 19)
- RETURN in WidgetQuestModel.getBonuses (line 25)
- RETURN in WidgetQuestModel.getBonusesType (line 32)
- RETURN in WidgetQuestModel.getCommonConditionId (line 35)
- RETURN in WidgetQuestModel.getSpecialConditionIds (line 41)
- RETURN in WidgetQuestModel.getSpecialConditionIdsType (line 48)

## Name references

- super in WidgetQuestModel.__init__ (line 10)
- WidgetQuestModel in WidgetQuestModel.__init__ (line 10)
- self in WidgetQuestModel.__init__ (line 10)
- properties in WidgetQuestModel.__init__ (line 10)
- commands in WidgetQuestModel.__init__ (line 10)
- self in WidgetQuestModel.getCountdown (line 13)
- self in WidgetQuestModel.setCountdown (line 16)
- value in WidgetQuestModel.setCountdown (line 16)
- self in WidgetQuestModel.getMissionType (line 19)
- self in WidgetQuestModel.setMissionType (line 22)
- value in WidgetQuestModel.setMissionType (line 22)
- self in WidgetQuestModel.getBonuses (line 25)
- self in WidgetQuestModel.setBonuses (line 28)
- value in WidgetQuestModel.setBonuses (line 28)
- BonusModel in WidgetQuestModel.getBonusesType (line 32)
- self in WidgetQuestModel.getCommonConditionId (line 35)
- self in WidgetQuestModel.setCommonConditionId (line 38)
- value in WidgetQuestModel.setCommonConditionId (line 38)
- self in WidgetQuestModel.getSpecialConditionIds (line 41)
- self in WidgetQuestModel.setSpecialConditionIds (line 44)
- value in WidgetQuestModel.setSpecialConditionIds (line 44)
- int in WidgetQuestModel.getSpecialConditionIdsType (line 48)
- super in WidgetQuestModel._initialize (line 51)
- WidgetQuestModel in WidgetQuestModel._initialize (line 51)
- self in WidgetQuestModel._initialize (line 51)
- self in WidgetQuestModel._initialize (line 52)
- self in WidgetQuestModel._initialize (line 53)
- self in WidgetQuestModel._initialize (line 54)
- Array in WidgetQuestModel._initialize (line 54)
- self in WidgetQuestModel._initialize (line 55)
- self in WidgetQuestModel._initialize (line 56)
- Array in WidgetQuestModel._initialize (line 56)
