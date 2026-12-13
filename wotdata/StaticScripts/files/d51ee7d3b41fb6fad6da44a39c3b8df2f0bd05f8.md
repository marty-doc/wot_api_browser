# Static script analysis

- Source: scripts/client/gui/shared/tooltips/vehicle_roles.pyc
- Source type: loose
- Package: 
- SHA-1: 6f53e1d21d812308e33840d091f164841d1c64d2
- Status: **BYTECODE_DECOMPILED**
- Module: vehicle_roles

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- VehicleRolesTooltipContentWindowData — class (line 8)
  - Bases: ToolTipBaseData
- VehicleRolesTooltipContentWindowData.__init__ — method (line 10)
  - Arguments: self; context
- VehicleRolesTooltipContentWindowData.getDisplayableData — method (line 13)
  - Arguments: self; vehicleCD

## Imports and inheritance

- vehicle_roles -> __future__ (IMPORTS, line 2)
- vehicle_roles -> gui.shared.tooltips (IMPORTS, line 3)
- vehicle_roles -> gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS (IMPORTS, line 4)
- vehicle_roles -> gui.impl.backport.backport_tooltip (IMPORTS, line 5)
- vehicle_roles -> gui.impl.lobby.tooltips.vehicle_role_descr_view (IMPORTS, line 6)
- vehicle_roles.VehicleRolesTooltipContentWindowData -> ToolTipBaseData (INHERITS, line 8)

## Function and method calls

- VehicleRolesTooltipContentWindowData.__init__ -> super().__init__ (line 11)
- VehicleRolesTooltipContentWindowData.__init__ -> super (line 11)
- VehicleRolesTooltipContentWindowData.getDisplayableData -> DecoratedTooltipWindow (line 14)
- VehicleRolesTooltipContentWindowData.getDisplayableData -> VehicleRolesTooltipView (line 14)

## Attribute access

- super().__init__ [LOAD] (line 11)
- TOOLTIPS_CONSTANTS.VEHICLE_ROLES [LOAD] (line 11)

## Control flow and exception handling

- RETURN in VehicleRolesTooltipContentWindowData.getDisplayableData (line 14)

## Name references

- super in VehicleRolesTooltipContentWindowData.__init__ (line 11)
- VehicleRolesTooltipContentWindowData in VehicleRolesTooltipContentWindowData.__init__ (line 11)
- self in VehicleRolesTooltipContentWindowData.__init__ (line 11)
- context in VehicleRolesTooltipContentWindowData.__init__ (line 11)
- TOOLTIPS_CONSTANTS in VehicleRolesTooltipContentWindowData.__init__ (line 11)
- DecoratedTooltipWindow in VehicleRolesTooltipContentWindowData.getDisplayableData (line 14)
- VehicleRolesTooltipView in VehicleRolesTooltipContentWindowData.getDisplayableData (line 14)
- vehicleCD in VehicleRolesTooltipContentWindowData.getDisplayableData (line 14)
- False in VehicleRolesTooltipContentWindowData.getDisplayableData (line 14)
