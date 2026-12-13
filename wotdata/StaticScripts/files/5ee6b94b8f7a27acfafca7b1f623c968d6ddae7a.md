# Static script analysis

- Source: scripts/client/SpecBoostModeComponent.pyc
- Source type: loose
- Package: 
- SHA-1: 677cc62ded9a3463d1ae93bd736268ba0ecd341f
- Status: **BYTECODE_DECOMPILED**
- Module: SpecBoostModeComponent

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SpecBoostModeComponent — class (line 19)
  - Bases: VehicleDynamicComponent; IMechanicComponent; IMechanicCommandsComponent; IMechanicStatesComponent
  - Decorators: Call(func=Attribute(value=Name(id='ReprInjector', ctx=Load()), attr='withParent', ctx=Load()), args=[], keywords=[], starargs=None, kwargs=None)
- SpecBoostModeComponent.__init__ — method (line 23)
  - Arguments: self
- SpecBoostModeComponent.vehicleMechanicKey — property (line 32)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- SpecBoostModeComponent.commandsEvents — property (line 36)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- SpecBoostModeComponent.statesEvents — property (line 40)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- SpecBoostModeComponent.getComponentParams — method (line 44)
  - Arguments: self
- SpecBoostModeComponent.getMechanicState — method (line 47)
  - Arguments: self
- SpecBoostModeComponent.set_status — method (line 50)
  - Arguments: self; _
- SpecBoostModeComponent.onDestroy — method (line 53)
  - Arguments: self
- SpecBoostModeComponent.tryActivate — method (line 58)
  - Arguments: self
- SpecBoostModeComponent._collectComponentParams — method (line 63)
  - Arguments: self; typeDescriptor
- SpecBoostModeComponent._collectComponentParams.mechanicParams — assignment (line 65)
- SpecBoostModeComponent._onAppearanceReady — method (line 68)
  - Arguments: self
- SpecBoostModeComponent._onComponentAppearanceUpdate — method (line 73)
  - Arguments: self
- SpecBoostModeComponent.__updateMechanicState — method (line 78)
  - Arguments: self

## Imports and inheritance

- SpecBoostModeComponent -> __future__ (IMPORTS, line 2)
- SpecBoostModeComponent -> typing (IMPORTS, line 3)
- SpecBoostModeComponent -> constants (IMPORTS, line 4)
- SpecBoostModeComponent -> gui.shared.utils.decorators (IMPORTS, line 5)
- SpecBoostModeComponent -> items.vehicle_mechanics_types (IMPORTS, line 6)
- SpecBoostModeComponent -> vehicles.components.vehicle_component (IMPORTS, line 7)
- SpecBoostModeComponent -> vehicles.components.vehicle_prefabs (IMPORTS, line 8)
- SpecBoostModeComponent -> vehicles.mechanics.common (IMPORTS, line 9)
- SpecBoostModeComponent -> vehicles.mechanics.generic_mechanics.spec_boost_mode (IMPORTS, line 10)
- SpecBoostModeComponent -> vehicles.mechanics.mechanic_commands (IMPORTS, line 11)
- SpecBoostModeComponent -> vehicles.mechanics.mechanic_constants (IMPORTS, line 12)
- SpecBoostModeComponent -> vehicles.mechanics.mechanic_states (IMPORTS, line 13)
- SpecBoostModeComponent -> vehicles.mechanics.mechanic_helpers (IMPORTS, line 14)
- SpecBoostModeComponent -> vehicles.mechanics.mechanic_commands (IMPORTS, line 16)
- SpecBoostModeComponent -> vehicles.mechanics.mechanic_states (IMPORTS, line 17)
- SpecBoostModeComponent.SpecBoostModeComponent -> VehicleDynamicComponent (INHERITS, line 19)
- SpecBoostModeComponent.SpecBoostModeComponent -> IMechanicComponent (INHERITS, line 19)
- SpecBoostModeComponent.SpecBoostModeComponent -> IMechanicCommandsComponent (INHERITS, line 19)
- SpecBoostModeComponent.SpecBoostModeComponent -> IMechanicStatesComponent (INHERITS, line 19)

## Function and method calls

- SpecBoostModeComponent.__init__ -> super().__init__ (line 24)
- SpecBoostModeComponent.__init__ -> super (line 24)
- SpecBoostModeComponent.__init__ -> createMechanicCommandsEvents (line 27)
- SpecBoostModeComponent.__init__ -> createMechanicStatesEvents (line 28)
- SpecBoostModeComponent.__init__ -> createMechanicPrefabSpawner (line 29)
- SpecBoostModeComponent.__init__ -> self._initComponent (line 30)
- SpecBoostModeComponent.vehicleMechanicKey -> VehicleMechanicKey (line 34)
- SpecBoostModeComponent.vehicleMechanicKey -> SpecBoostModeMechanicVariant.fromString (line 34)
- SpecBoostModeComponent.set_status -> self._updateComponentAppearance (line 51)
- SpecBoostModeComponent.onDestroy -> self.__commandsEvents.destroy (line 54)
- SpecBoostModeComponent.onDestroy -> self.__statesEvents.destroy (line 55)
- SpecBoostModeComponent.onDestroy -> super().onDestroy (line 56)
- SpecBoostModeComponent.onDestroy -> super (line 56)
- SpecBoostModeComponent.tryActivate -> self.__commandsEvents.processMechanicCommand (line 59)
- SpecBoostModeComponent.tryActivate -> self.getMechanicState (line 60)
- SpecBoostModeComponent.tryActivate -> self.cell.tryActivate (line 61)
- SpecBoostModeComponent._collectComponentParams -> super()._collectComponentParams (line 64)
- SpecBoostModeComponent._collectComponentParams -> super (line 64)
- SpecBoostModeComponent._collectComponentParams -> getVehicleDescrMechanicParams (line 65)
- SpecBoostModeComponent._collectComponentParams -> SpecBoostModeMechanicParams.fromMechanicParams (line 66)
- SpecBoostModeComponent._onAppearanceReady -> super()._onAppearanceReady (line 69)
- SpecBoostModeComponent._onAppearanceReady -> super (line 69)
- SpecBoostModeComponent._onAppearanceReady -> self.__updateMechanicState (line 70)
- SpecBoostModeComponent._onAppearanceReady -> self.__statesEvents.processStatePrepared (line 71)
- SpecBoostModeComponent._onComponentAppearanceUpdate -> super()._onComponentAppearanceUpdate (line 74)
- SpecBoostModeComponent._onComponentAppearanceUpdate -> super (line 74)
- SpecBoostModeComponent._onComponentAppearanceUpdate -> self.__updateMechanicState (line 75)
- SpecBoostModeComponent._onComponentAppearanceUpdate -> self.__statesEvents.updateMechanicState (line 76)
- SpecBoostModeComponent._onComponentAppearanceUpdate -> self.getMechanicState (line 76)
- SpecBoostModeComponent.__updateMechanicState -> SpecBoostModeMechanicState.fromComponentStatus (line 79)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 15)
- super().__init__ [LOAD] (line 24)
- self.__componentParams [STORE] (line 25)
- self.__mechanicState [STORE] (line 26)
- self.__commandsEvents [STORE] (line 27)
- self.__statesEvents [STORE] (line 28)
- self.__mechanicPrefabSpawner [STORE] (line 29)
- self.entity [LOAD] (line 29)
- self._initComponent [LOAD] (line 30)
- VehicleMechanic.SPEC_BOOST_MODE [LOAD] (line 34)
- SpecBoostModeMechanicVariant.fromString [LOAD] (line 34)
- self.mechanicVariant [LOAD] (line 34)
- self.__commandsEvents [LOAD] (line 38)
- self.__statesEvents [LOAD] (line 42)
- self.__componentParams [LOAD] (line 45)
- self.__mechanicState [LOAD] (line 48)
- self._updateComponentAppearance [LOAD] (line 51)
- self.__commandsEvents.destroy [LOAD] (line 54)
- self.__commandsEvents [LOAD] (line 54)
- self.__statesEvents.destroy [LOAD] (line 55)
- self.__statesEvents [LOAD] (line 55)
- super().onDestroy [LOAD] (line 56)
- self.__commandsEvents.processMechanicCommand [LOAD] (line 59)
- self.__commandsEvents [LOAD] (line 59)
- VehicleMechanicCommand.ACTIVATE [LOAD] (line 59)
- self.getMechanicState().state [LOAD] (line 60)
- self.getMechanicState [LOAD] (line 60)
- PHASED_MECHANIC_STATE.READY [LOAD] (line 60)
- self.cell.tryActivate [LOAD] (line 61)
- self.cell [LOAD] (line 61)
- super()._collectComponentParams [LOAD] (line 64)
- self.vehicleMechanicKey [LOAD] (line 65)
- self.__componentParams [STORE] (line 66)
- SpecBoostModeMechanicParams.fromMechanicParams [LOAD] (line 66)
- super()._onAppearanceReady [LOAD] (line 69)
- self.__updateMechanicState [LOAD] (line 70)
- self.__statesEvents.processStatePrepared [LOAD] (line 71)
- self.__statesEvents [LOAD] (line 71)
- super()._onComponentAppearanceUpdate [LOAD] (line 74)
- self.__updateMechanicState [LOAD] (line 75)
- self.__statesEvents.updateMechanicState [LOAD] (line 76)
- self.__statesEvents [LOAD] (line 76)
- self.getMechanicState [LOAD] (line 76)
- self.__mechanicState [STORE] (line 79)
- self.status [LOAD] (line 79)
- SpecBoostModeMechanicState.fromComponentStatus [LOAD] (line 79)
- self.status [LOAD] (line 79)

## Control flow and exception handling

- IF in SpecBoostModeComponent (line 15)
- ATTRIBUTE_ASSIGNMENT in SpecBoostModeComponent.__init__ (line 25)
- ATTRIBUTE_ASSIGNMENT in SpecBoostModeComponent.__init__ (line 26)
- ATTRIBUTE_ASSIGNMENT in SpecBoostModeComponent.__init__ (line 27)
- ATTRIBUTE_ASSIGNMENT in SpecBoostModeComponent.__init__ (line 28)
- ATTRIBUTE_ASSIGNMENT in SpecBoostModeComponent.__init__ (line 29)
- RETURN in SpecBoostModeComponent.vehicleMechanicKey (line 34)
- RETURN in SpecBoostModeComponent.commandsEvents (line 38)
- RETURN in SpecBoostModeComponent.statesEvents (line 42)
- RETURN in SpecBoostModeComponent.getComponentParams (line 45)
- RETURN in SpecBoostModeComponent.getMechanicState (line 48)
- IF in SpecBoostModeComponent.tryActivate (line 60)
- ATTRIBUTE_ASSIGNMENT in SpecBoostModeComponent._collectComponentParams (line 66)
- ATTRIBUTE_ASSIGNMENT in SpecBoostModeComponent.__updateMechanicState (line 79)
- RETURN in SpecBoostModeComponent.__updateMechanicState (line 80)

## Name references

- typing in SpecBoostModeComponent (line 15)
- super in SpecBoostModeComponent.__init__ (line 24)
- SpecBoostModeComponent in SpecBoostModeComponent.__init__ (line 24)
- self in SpecBoostModeComponent.__init__ (line 24)
- self in SpecBoostModeComponent.__init__ (line 25)
- DEFAULT_SPEC_BOOST_MODE_PARAMS in SpecBoostModeComponent.__init__ (line 25)
- self in SpecBoostModeComponent.__init__ (line 26)
- DEFAULT_SPEC_BOOST_MODE_STATE in SpecBoostModeComponent.__init__ (line 26)
- self in SpecBoostModeComponent.__init__ (line 27)
- createMechanicCommandsEvents in SpecBoostModeComponent.__init__ (line 27)
- self in SpecBoostModeComponent.__init__ (line 27)
- self in SpecBoostModeComponent.__init__ (line 28)
- createMechanicStatesEvents in SpecBoostModeComponent.__init__ (line 28)
- self in SpecBoostModeComponent.__init__ (line 28)
- self in SpecBoostModeComponent.__init__ (line 29)
- createMechanicPrefabSpawner in SpecBoostModeComponent.__init__ (line 29)
- self in SpecBoostModeComponent.__init__ (line 29)
- self in SpecBoostModeComponent.__init__ (line 29)
- self in SpecBoostModeComponent.__init__ (line 30)
- VehicleMechanicKey in SpecBoostModeComponent.vehicleMechanicKey (line 34)
- VehicleMechanic in SpecBoostModeComponent.vehicleMechanicKey (line 34)
- SpecBoostModeMechanicVariant in SpecBoostModeComponent.vehicleMechanicKey (line 34)
- self in SpecBoostModeComponent.vehicleMechanicKey (line 34)
- self in SpecBoostModeComponent.commandsEvents (line 38)
- self in SpecBoostModeComponent.statesEvents (line 42)
- self in SpecBoostModeComponent.getComponentParams (line 45)
- self in SpecBoostModeComponent.getMechanicState (line 48)
- self in SpecBoostModeComponent.set_status (line 51)
- self in SpecBoostModeComponent.onDestroy (line 54)
- self in SpecBoostModeComponent.onDestroy (line 55)
- super in SpecBoostModeComponent.onDestroy (line 56)
- SpecBoostModeComponent in SpecBoostModeComponent.onDestroy (line 56)
- self in SpecBoostModeComponent.onDestroy (line 56)
- self in SpecBoostModeComponent.tryActivate (line 59)
- VehicleMechanicCommand in SpecBoostModeComponent.tryActivate (line 59)
- self in SpecBoostModeComponent.tryActivate (line 60)
- PHASED_MECHANIC_STATE in SpecBoostModeComponent.tryActivate (line 60)
- self in SpecBoostModeComponent.tryActivate (line 61)
- super in SpecBoostModeComponent._collectComponentParams (line 64)
- SpecBoostModeComponent in SpecBoostModeComponent._collectComponentParams (line 64)
- self in SpecBoostModeComponent._collectComponentParams (line 64)
- typeDescriptor in SpecBoostModeComponent._collectComponentParams (line 64)
- getVehicleDescrMechanicParams in SpecBoostModeComponent._collectComponentParams (line 65)
- typeDescriptor in SpecBoostModeComponent._collectComponentParams (line 65)
- self in SpecBoostModeComponent._collectComponentParams (line 65)
- self in SpecBoostModeComponent._collectComponentParams (line 66)
- SpecBoostModeMechanicParams in SpecBoostModeComponent._collectComponentParams (line 66)
- mechanicParams in SpecBoostModeComponent._collectComponentParams (line 66)
- super in SpecBoostModeComponent._onAppearanceReady (line 69)
- SpecBoostModeComponent in SpecBoostModeComponent._onAppearanceReady (line 69)
- self in SpecBoostModeComponent._onAppearanceReady (line 69)
- self in SpecBoostModeComponent._onAppearanceReady (line 70)
- self in SpecBoostModeComponent._onAppearanceReady (line 71)
- super in SpecBoostModeComponent._onComponentAppearanceUpdate (line 74)
- SpecBoostModeComponent in SpecBoostModeComponent._onComponentAppearanceUpdate (line 74)
- self in SpecBoostModeComponent._onComponentAppearanceUpdate (line 74)
- kwargs in SpecBoostModeComponent._onComponentAppearanceUpdate (line 74)
- self in SpecBoostModeComponent._onComponentAppearanceUpdate (line 75)
- self in SpecBoostModeComponent._onComponentAppearanceUpdate (line 76)
- self in SpecBoostModeComponent._onComponentAppearanceUpdate (line 76)
- self in SpecBoostModeComponent.__updateMechanicState (line 79)
- self in SpecBoostModeComponent.__updateMechanicState (line 79)
- None in SpecBoostModeComponent.__updateMechanicState (line 79)
- SpecBoostModeMechanicState in SpecBoostModeComponent.__updateMechanicState (line 79)
- self in SpecBoostModeComponent.__updateMechanicState (line 79)
- DEFAULT_SPEC_BOOST_MODE_STATE in SpecBoostModeComponent.__updateMechanicState (line 79)
