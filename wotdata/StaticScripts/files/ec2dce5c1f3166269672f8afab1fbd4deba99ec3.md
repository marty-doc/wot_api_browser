# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/special_vehicle_param_model.pyc
- Source type: loose
- Package: 
- SHA-1: f26fad4671bc3ec7075040ae738635325807945f
- Status: **BYTECODE_DECOMPILED**
- Module: special_vehicle_param_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SpecialVehicleParamModel — class (line 4)
  - Bases: VehicleParamViewModel
- SpecialVehicleParamModel.__slots__ — assignment (line 5)
- SpecialVehicleParamModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=9); Num(n=0)
- SpecialVehicleParamModel.getTemplate — method (line 10)
  - Arguments: self
- SpecialVehicleParamModel.setTemplate — method (line 13)
  - Arguments: self; value
- SpecialVehicleParamModel.getMeasureUnit — method (line 16)
  - Arguments: self
- SpecialVehicleParamModel.setMeasureUnit — method (line 19)
  - Arguments: self; value
- SpecialVehicleParamModel._initialize — method (line 22)
  - Arguments: self

## Imports and inheritance

- special_vehicle_param_model -> gui.impl.gen.view_models.views.lobby.hangar.sub_views.vehicle_param_view_model (IMPORTS, line 2)
- special_vehicle_param_model.SpecialVehicleParamModel -> VehicleParamViewModel (INHERITS, line 4)

## Function and method calls

- SpecialVehicleParamModel.__init__ -> super().__init__ (line 8)
- SpecialVehicleParamModel.__init__ -> super (line 8)
- SpecialVehicleParamModel.getTemplate -> self._getString (line 11)
- SpecialVehicleParamModel.setTemplate -> self._setString (line 14)
- SpecialVehicleParamModel.getMeasureUnit -> self._getString (line 17)
- SpecialVehicleParamModel.setMeasureUnit -> self._setString (line 20)
- SpecialVehicleParamModel._initialize -> super()._initialize (line 23)
- SpecialVehicleParamModel._initialize -> super (line 23)
- SpecialVehicleParamModel._initialize -> self._addStringProperty (line 24)
- SpecialVehicleParamModel._initialize -> self._addStringProperty (line 25)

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

- RETURN in SpecialVehicleParamModel.getTemplate (line 11)
- RETURN in SpecialVehicleParamModel.getMeasureUnit (line 17)

## Name references

- super in SpecialVehicleParamModel.__init__ (line 8)
- SpecialVehicleParamModel in SpecialVehicleParamModel.__init__ (line 8)
- self in SpecialVehicleParamModel.__init__ (line 8)
- properties in SpecialVehicleParamModel.__init__ (line 8)
- commands in SpecialVehicleParamModel.__init__ (line 8)
- self in SpecialVehicleParamModel.getTemplate (line 11)
- self in SpecialVehicleParamModel.setTemplate (line 14)
- value in SpecialVehicleParamModel.setTemplate (line 14)
- self in SpecialVehicleParamModel.getMeasureUnit (line 17)
- self in SpecialVehicleParamModel.setMeasureUnit (line 20)
- value in SpecialVehicleParamModel.setMeasureUnit (line 20)
- super in SpecialVehicleParamModel._initialize (line 23)
- SpecialVehicleParamModel in SpecialVehicleParamModel._initialize (line 23)
- self in SpecialVehicleParamModel._initialize (line 23)
- self in SpecialVehicleParamModel._initialize (line 24)
- self in SpecialVehicleParamModel._initialize (line 25)
