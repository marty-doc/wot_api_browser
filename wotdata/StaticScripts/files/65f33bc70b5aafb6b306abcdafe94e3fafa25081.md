# Static script analysis

- Source: scripts/client/gui/impl/lobby/tank_setup/tooltips/deconstruct_from_vehicle_tooltip.pyc
- Source type: loose
- Package: 
- SHA-1: e8509d2642f919e86bd16b254ea45ede0f644b5e
- Status: **BYTECODE_DECOMPILED**
- Module: deconstruct_from_vehicle_tooltip

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- DeconstructFromVehicleTooltip — class (line 7)
  - Bases: ViewImpl
- DeconstructFromVehicleTooltip.__slots__ — assignment (line 8)
- DeconstructFromVehicleTooltip.__init__ — method (line 10)
  - Arguments: self; equipmentName; vehicleNames; layoutID
  - Defaults: Call(func=Attribute(value=Attribute(value=Attribute(value=Attribute(value=Attribute(value=Name(id='R', ctx=Load()), attr='views', ctx=Load()), attr='lobby', ctx=Load()), attr='tanksetup', ctx=Load()), attr='tooltips', ctx=Load()), attr='DeconstructFromVehicleTooltip', ctx=Load()), args=[], keywords=[], starargs=None, kwargs=None)
- DeconstructFromVehicleTooltip.__init__.settings — assignment (line 11)
- DeconstructFromVehicleTooltip.viewModel — property (line 17)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- DeconstructFromVehicleTooltip._initialize — method (line 21)
  - Arguments: self
- DeconstructFromVehicleTooltip._initialize.vehicleNames — assignment (line 24)

## Imports and inheritance

- deconstruct_from_vehicle_tooltip -> frameworks.wulf (IMPORTS, line 2)
- deconstruct_from_vehicle_tooltip -> gui.impl.gen.view_models.views.lobby.tank_setup.tooltips.deconstruct_from_vehicle_tooltip_model (IMPORTS, line 3)
- deconstruct_from_vehicle_tooltip -> gui.impl.pub (IMPORTS, line 4)
- deconstruct_from_vehicle_tooltip -> gui.impl.gen (IMPORTS, line 5)
- deconstruct_from_vehicle_tooltip.DeconstructFromVehicleTooltip -> ViewImpl (INHERITS, line 7)

## Function and method calls

- DeconstructFromVehicleTooltip.__init__ -> ViewSettings (line 11)
- DeconstructFromVehicleTooltip.__init__ -> DeconstructFromVehicleTooltipModel (line 12)
- DeconstructFromVehicleTooltip.__init__ -> super().__init__ (line 15)
- DeconstructFromVehicleTooltip.__init__ -> super (line 15)
- DeconstructFromVehicleTooltip.viewModel -> super().getViewModel (line 19)
- DeconstructFromVehicleTooltip.viewModel -> super (line 19)
- DeconstructFromVehicleTooltip._initialize -> super()._initialize (line 22)
- DeconstructFromVehicleTooltip._initialize -> super (line 22)
- DeconstructFromVehicleTooltip._initialize -> self.viewModel.transaction (line 23)
- DeconstructFromVehicleTooltip._initialize -> model.getVehicleNames (line 24)
- DeconstructFromVehicleTooltip._initialize -> vehicleNames.clear (line 25)
- DeconstructFromVehicleTooltip._initialize -> vehicleNames.addString (line 27)
- DeconstructFromVehicleTooltip._initialize -> vehicleNames.invalidate (line 29)
- DeconstructFromVehicleTooltip._initialize -> model.setEquipmentName (line 30)

## Attribute access

- settings.model [STORE] (line 12)
- self.equipmentName [STORE] (line 13)
- self.vehicleNames [STORE] (line 14)
- super().__init__ [LOAD] (line 15)
- super().getViewModel [LOAD] (line 19)
- super()._initialize [LOAD] (line 22)
- self.viewModel.transaction [LOAD] (line 23)
- self.viewModel [LOAD] (line 23)
- model.getVehicleNames [LOAD] (line 24)
- vehicleNames.clear [LOAD] (line 25)
- self.vehicleNames [LOAD] (line 26)
- vehicleNames.addString [LOAD] (line 27)
- vehicleNames.invalidate [LOAD] (line 29)
- model.setEquipmentName [LOAD] (line 30)
- self.equipmentName [LOAD] (line 30)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in DeconstructFromVehicleTooltip.__init__ (line 12)
- ATTRIBUTE_ASSIGNMENT in DeconstructFromVehicleTooltip.__init__ (line 13)
- ATTRIBUTE_ASSIGNMENT in DeconstructFromVehicleTooltip.__init__ (line 14)
- RETURN in DeconstructFromVehicleTooltip.viewModel (line 19)
- WITH in DeconstructFromVehicleTooltip._initialize (line 23)
- FOR in DeconstructFromVehicleTooltip._initialize (line 26)

## Name references

- ViewSettings in DeconstructFromVehicleTooltip.__init__ (line 11)
- layoutID in DeconstructFromVehicleTooltip.__init__ (line 11)
- settings in DeconstructFromVehicleTooltip.__init__ (line 12)
- DeconstructFromVehicleTooltipModel in DeconstructFromVehicleTooltip.__init__ (line 12)
- self in DeconstructFromVehicleTooltip.__init__ (line 13)
- equipmentName in DeconstructFromVehicleTooltip.__init__ (line 13)
- self in DeconstructFromVehicleTooltip.__init__ (line 14)
- vehicleNames in DeconstructFromVehicleTooltip.__init__ (line 14)
- super in DeconstructFromVehicleTooltip.__init__ (line 15)
- DeconstructFromVehicleTooltip in DeconstructFromVehicleTooltip.__init__ (line 15)
- self in DeconstructFromVehicleTooltip.__init__ (line 15)
- settings in DeconstructFromVehicleTooltip.__init__ (line 15)
- super in DeconstructFromVehicleTooltip.viewModel (line 19)
- DeconstructFromVehicleTooltip in DeconstructFromVehicleTooltip.viewModel (line 19)
- self in DeconstructFromVehicleTooltip.viewModel (line 19)
- super in DeconstructFromVehicleTooltip._initialize (line 22)
- DeconstructFromVehicleTooltip in DeconstructFromVehicleTooltip._initialize (line 22)
- self in DeconstructFromVehicleTooltip._initialize (line 22)
- args in DeconstructFromVehicleTooltip._initialize (line 22)
- kwargs in DeconstructFromVehicleTooltip._initialize (line 22)
- self in DeconstructFromVehicleTooltip._initialize (line 23)
- model in DeconstructFromVehicleTooltip._initialize (line 24)
- vehicleNames in DeconstructFromVehicleTooltip._initialize (line 25)
- self in DeconstructFromVehicleTooltip._initialize (line 26)
- vehicleNames in DeconstructFromVehicleTooltip._initialize (line 27)
- vehicle in DeconstructFromVehicleTooltip._initialize (line 27)
- vehicleNames in DeconstructFromVehicleTooltip._initialize (line 29)
- model in DeconstructFromVehicleTooltip._initialize (line 30)
- self in DeconstructFromVehicleTooltip._initialize (line 30)
