# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/common/missions/premium_mission_model.py
- Source type: loose
- Package: 
- SHA-1: e88e39e84e9d27e630f77ed61202ed213dfa1408
- Status: **SOURCE_PARSED**
- Module: premium_mission_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PremiumMissionModel — class (line 4)
  - Bases: QuestModel
- PremiumMissionModel.__slots__ — assignment (line 5)
- PremiumMissionModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=12); Num(n=0)
- PremiumMissionModel.getIcon — method (line 10)
  - Arguments: self
- PremiumMissionModel.setIcon — method (line 13)
  - Arguments: self; value
- PremiumMissionModel._initialize — method (line 16)
  - Arguments: self

## Imports and inheritance

- premium_mission_model -> gui.impl.gen.view_models.common.missions.quest_model (IMPORTS, line 2)
- premium_mission_model.PremiumMissionModel -> QuestModel (INHERITS, line 4)

## Function and method calls

- PremiumMissionModel.__init__ -> super().__init__ (line 8)
- PremiumMissionModel.__init__ -> super (line 8)
- PremiumMissionModel.getIcon -> self._getString (line 11)
- PremiumMissionModel.setIcon -> self._setString (line 14)
- PremiumMissionModel._initialize -> super()._initialize (line 17)
- PremiumMissionModel._initialize -> super (line 17)
- PremiumMissionModel._initialize -> self._addStringProperty (line 18)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- super()._initialize [LOAD] (line 17)
- self._addStringProperty [LOAD] (line 18)

## Control flow and exception handling

- RETURN in PremiumMissionModel.getIcon (line 11)

## Name references

- super in PremiumMissionModel.__init__ (line 8)
- PremiumMissionModel in PremiumMissionModel.__init__ (line 8)
- self in PremiumMissionModel.__init__ (line 8)
- properties in PremiumMissionModel.__init__ (line 8)
- commands in PremiumMissionModel.__init__ (line 8)
- self in PremiumMissionModel.getIcon (line 11)
- self in PremiumMissionModel.setIcon (line 14)
- value in PremiumMissionModel.setIcon (line 14)
- super in PremiumMissionModel._initialize (line 17)
- PremiumMissionModel in PremiumMissionModel._initialize (line 17)
- self in PremiumMissionModel._initialize (line 17)
- self in PremiumMissionModel._initialize (line 18)
