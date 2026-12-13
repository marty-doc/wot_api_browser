# Static script analysis

- Source: scripts/client/vehicles/components/component_interfaces.pyc
- Source type: loose
- Package: 
- SHA-1: 3f69792b9a45473a0677e9a7a43a6f25a7b854d5
- Status: **BYTECODE_DECOMPILED**
- Module: component_interfaces

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- IVehicleSlotComponent — class (line 8)
  - Bases: object
  - Decorators: Call(func=Attribute(value=Name(id='ReprInjector', ctx=Load()), attr='simple', ctx=Load()), args=[Tuple(elts=[Str(s='getVehicleSlotName'), Str(s='slotName')], ctx=Load())], keywords=[], starargs=None, kwargs=None)
- IVehicleSlotComponent.getVehicleSlotName — method (line 12)
  - Arguments: self
- IVehicleGunSlotComponent — class (line 16)
  - Bases: IVehicleSlotComponent
- IVehicleGunSlotComponent.getGunInstallationIndex — method (line 18)
  - Arguments: self
- IVehicleGunSlotComponent.getVehicleSlotName — method (line 21)
  - Arguments: self

## Imports and inheritance

- component_interfaces -> __future__ (IMPORTS, line 2)
- component_interfaces -> GenericComponents (IMPORTS, line 3)
- component_interfaces -> constants (IMPORTS, line 4)
- component_interfaces -> gui.shared.utils.decorators (IMPORTS, line 5)
- component_interfaces -> items.components.gun_installation_components (IMPORTS, line 6)
- component_interfaces.IVehicleSlotComponent -> object (INHERITS, line 8)
- component_interfaces.IVehicleGunSlotComponent -> IVehicleSlotComponent (INHERITS, line 16)

## Function and method calls

- IVehicleGunSlotComponent.getVehicleSlotName -> GunInstallationSlot.getPartSlotNameByIndex (line 22)
- IVehicleGunSlotComponent.getVehicleSlotName -> self.getGunInstallationIndex (line 22)

## Attribute access

- GunInstallationSlot.getPartSlotNameByIndex [LOAD] (line 22)
- self.getGunInstallationIndex [LOAD] (line 22)

## Control flow and exception handling

- RETURN in IVehicleSlotComponent.getVehicleSlotName (line 13)
- RETURN in IVehicleGunSlotComponent.getGunInstallationIndex (line 19)
- RETURN in IVehicleGunSlotComponent.getVehicleSlotName (line 22)

## Name references

- COMPOSITION_ROOT_SLOT_NAME in IVehicleSlotComponent.getVehicleSlotName (line 13)
- DEFAULT_GUN_INSTALLATION_INDEX in IVehicleGunSlotComponent.getGunInstallationIndex (line 19)
- GunInstallationSlot in IVehicleGunSlotComponent.getVehicleSlotName (line 22)
- self in IVehicleGunSlotComponent.getVehicleSlotName (line 22)
