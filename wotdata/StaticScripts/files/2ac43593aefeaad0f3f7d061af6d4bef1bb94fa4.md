# Static script analysis

- Source: scripts/client/comp7_core/gui/impl/lobby/hangar/presenters/comp7_core_vehicle_filters_presenter.pyc
- Source type: loose
- Package: 
- SHA-1: 83b2c37c693e9865572810ab1e050eafbda3df29
- Status: **BYTECODE_DECOMPILED**
- Module: comp7_core_vehicle_filters_presenter

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- Comp7CoreVehicleFiltersDataProvider — class (line 9)
  - Bases: VehicleFiltersDataProvider
- Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection — classmethod (line 11)
  - Arguments: cls
  - Decorators: Name(id='classmethod', ctx=Load())
- Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection.specialSection — assignment (line 13)

## Imports and inheritance

- comp7_core_vehicle_filters_presenter -> __future__ (IMPORTS, line 2)
- comp7_core_vehicle_filters_presenter -> typing (IMPORTS, line 3)
- comp7_core_vehicle_filters_presenter -> gui.filters.carousel_filter (IMPORTS, line 4)
- comp7_core_vehicle_filters_presenter -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter (IMPORTS, line 5)
- comp7_core_vehicle_filters_presenter -> typing (IMPORTS, line 7)
- comp7_core_vehicle_filters_presenter.Comp7CoreVehicleFiltersDataProvider -> VehicleFiltersDataProvider (INHERITS, line 9)

## Function and method calls

- Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection -> super()._getBaseSpecialSection (line 13)
- Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection -> super (line 13)
- Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection -> specialSection.append (line 14)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 6)
- super()._getBaseSpecialSection [LOAD] (line 13)
- specialSection.append [LOAD] (line 14)
- FILTER_KEYS.EVENT [LOAD] (line 14)

## Control flow and exception handling

- IF in comp7_core_vehicle_filters_presenter (line 6)
- RETURN in Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection (line 15)

## Name references

- typing in comp7_core_vehicle_filters_presenter (line 6)
- super in Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection (line 13)
- Comp7CoreVehicleFiltersDataProvider in Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection (line 13)
- cls in Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection (line 13)
- specialSection in Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection (line 14)
- FILTER_KEYS in Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection (line 14)
- specialSection in Comp7CoreVehicleFiltersDataProvider._getBaseSpecialSection (line 15)
