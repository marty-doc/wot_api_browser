# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicle_model.py
- Source type: loose
- Package: 
- SHA-1: e9cb5d516a20d64f96692ceb5f2121d1a0ba9d7a
- Status: **SOURCE_PARSED**
- Module: seniority_awards_vehicle_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SeniorityAwardsVehicleModel — class (line 4)
  - Bases: VehicleModel
- SeniorityAwardsVehicleModel.__slots__ — assignment (line 5)
- SeniorityAwardsVehicleModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=12); Num(n=0)
- SeniorityAwardsVehicleModel.getDescription — method (line 10)
  - Arguments: self
- SeniorityAwardsVehicleModel.setDescription — method (line 13)
  - Arguments: self; value
- SeniorityAwardsVehicleModel.getVehicleId — method (line 16)
  - Arguments: self
- SeniorityAwardsVehicleModel.setVehicleId — method (line 19)
  - Arguments: self; value
- SeniorityAwardsVehicleModel._initialize — method (line 22)
  - Arguments: self

## Imports and inheritance

- seniority_awards_vehicle_model -> gui.impl.gen.view_models.views.lobby.common.vehicle_model (IMPORTS, line 2)
- seniority_awards_vehicle_model.SeniorityAwardsVehicleModel -> VehicleModel (INHERITS, line 4)

## Function and method calls

- SeniorityAwardsVehicleModel.__init__ -> super().__init__ (line 8)
- SeniorityAwardsVehicleModel.__init__ -> super (line 8)
- SeniorityAwardsVehicleModel.getDescription -> self._getString (line 11)
- SeniorityAwardsVehicleModel.setDescription -> self._setString (line 14)
- SeniorityAwardsVehicleModel.getVehicleId -> self._getString (line 17)
- SeniorityAwardsVehicleModel.setVehicleId -> self._setString (line 20)
- SeniorityAwardsVehicleModel._initialize -> super()._initialize (line 23)
- SeniorityAwardsVehicleModel._initialize -> super (line 23)
- SeniorityAwardsVehicleModel._initialize -> self._addStringProperty (line 24)
- SeniorityAwardsVehicleModel._initialize -> self._addStringProperty (line 25)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- self._getString [LOAD] (line 17)
- self._setString [LOAD] (line 20)
- super()._initialize [LOAD] (line 23)
- self._addStringProperty [LOAD] (line 24)
- self._addStringProperty [LOAD] (line 25)

## Control flow and exception handling

- RETURN in SeniorityAwardsVehicleModel.getDescription (line 11)
- RETURN in SeniorityAwardsVehicleModel.getVehicleId (line 17)

## Name references

- super in SeniorityAwardsVehicleModel.__init__ (line 8)
- SeniorityAwardsVehicleModel in SeniorityAwardsVehicleModel.__init__ (line 8)
- self in SeniorityAwardsVehicleModel.__init__ (line 8)
- properties in SeniorityAwardsVehicleModel.__init__ (line 8)
- commands in SeniorityAwardsVehicleModel.__init__ (line 8)
- self in SeniorityAwardsVehicleModel.getDescription (line 11)
- self in SeniorityAwardsVehicleModel.setDescription (line 14)
- value in SeniorityAwardsVehicleModel.setDescription (line 14)
- self in SeniorityAwardsVehicleModel.getVehicleId (line 17)
- self in SeniorityAwardsVehicleModel.setVehicleId (line 20)
- value in SeniorityAwardsVehicleModel.setVehicleId (line 20)
- super in SeniorityAwardsVehicleModel._initialize (line 23)
- SeniorityAwardsVehicleModel in SeniorityAwardsVehicleModel._initialize (line 23)
- self in SeniorityAwardsVehicleModel._initialize (line 23)
- self in SeniorityAwardsVehicleModel._initialize (line 24)
- self in SeniorityAwardsVehicleModel._initialize (line 25)
