# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_model.py
- Source type: loose
- Package: 
- SHA-1: 986d83f1fc1f669e91be0fcae4dfffad19530b14
- Status: **SOURCE_PARSED**
- Module: crew_skill_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- CrewSkillModel — class (line 4)
  - Bases: SkillModel
- CrewSkillModel.__slots__ — assignment (line 5)
- CrewSkillModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=8); Num(n=0)
- CrewSkillModel.getCustomName — method (line 10)
  - Arguments: self
- CrewSkillModel.setCustomName — method (line 13)
  - Arguments: self; value
- CrewSkillModel._initialize — method (line 16)
  - Arguments: self

## Imports and inheritance

- crew_skill_model -> gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model (IMPORTS, line 2)
- crew_skill_model.CrewSkillModel -> SkillModel (INHERITS, line 4)

## Function and method calls

- CrewSkillModel.__init__ -> super().__init__ (line 8)
- CrewSkillModel.__init__ -> super (line 8)
- CrewSkillModel.getCustomName -> self._getString (line 11)
- CrewSkillModel.setCustomName -> self._setString (line 14)
- CrewSkillModel._initialize -> super()._initialize (line 17)
- CrewSkillModel._initialize -> super (line 17)
- CrewSkillModel._initialize -> self._addStringProperty (line 18)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- super()._initialize [LOAD] (line 17)
- self._addStringProperty [LOAD] (line 18)

## Control flow and exception handling

- RETURN in CrewSkillModel.getCustomName (line 11)

## Name references

- super in CrewSkillModel.__init__ (line 8)
- CrewSkillModel in CrewSkillModel.__init__ (line 8)
- self in CrewSkillModel.__init__ (line 8)
- properties in CrewSkillModel.__init__ (line 8)
- commands in CrewSkillModel.__init__ (line 8)
- self in CrewSkillModel.getCustomName (line 11)
- self in CrewSkillModel.setCustomName (line 14)
- value in CrewSkillModel.setCustomName (line 14)
- super in CrewSkillModel._initialize (line 17)
- CrewSkillModel in CrewSkillModel._initialize (line 17)
- self in CrewSkillModel._initialize (line 17)
- self in CrewSkillModel._initialize (line 18)
