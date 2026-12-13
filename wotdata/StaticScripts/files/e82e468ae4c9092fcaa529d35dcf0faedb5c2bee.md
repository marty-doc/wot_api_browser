# Static script analysis

- Source: scripts/client/PoiVehicleComponent.pyc
- Source type: loose
- Package: 
- SHA-1: ae37b803e44ecc57cb19845a8bffd78a19fedcd0
- Status: **BYTECODE_DECOMPILED**
- Module: PoiVehicleComponent

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PoiVehicleComponent — class (line 7)
  - Bases: PoiBaseComponent
- PoiVehicleComponent.__init__ — method (line 9)
  - Arguments: self
- PoiVehicleComponent.onDestroy — method (line 13)
  - Arguments: self
- PoiVehicleComponent._onAvatarReady — method (line 19)
  - Arguments: self
- PoiVehicleComponent._onAvatarReady.queue — assignment (line 21)

## Imports and inheritance

- PoiVehicleComponent -> __future__ (IMPORTS, line 2)
- PoiVehicleComponent -> CGF (IMPORTS, line 3)
- PoiVehicleComponent -> PoiBaseComponent (IMPORTS, line 4)
- PoiVehicleComponent -> points_of_interest.components (IMPORTS, line 5)
- PoiVehicleComponent.PoiVehicleComponent -> PoiBaseComponent (INHERITS, line 7)

## Function and method calls

- PoiVehicleComponent.__init__ -> super().__init__ (line 10)
- PoiVehicleComponent.__init__ -> super (line 10)
- PoiVehicleComponent.onDestroy -> self._poiGameObject.removeComponent (line 15)
- PoiVehicleComponent.onDestroy -> super().onDestroy (line 17)
- PoiVehicleComponent.onDestroy -> super (line 17)
- PoiVehicleComponent._onAvatarReady -> CGF.CommandQueue (line 21)
- PoiVehicleComponent._onAvatarReady -> queue.removeComponent (line 22)
- PoiVehicleComponent._onAvatarReady -> queue.createComponent (line 23)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self.__isDead [STORE] (line 11)
- self._poiGameObject [LOAD] (line 14)
- self._poiGameObject.removeComponent [LOAD] (line 15)
- self._poiGameObject [LOAD] (line 15)
- self.__isDead [STORE] (line 16)
- super().onDestroy [LOAD] (line 17)
- self.__isDead [LOAD] (line 20)
- CGF.CommandQueue [LOAD] (line 21)
- self.spaceID [LOAD] (line 21)
- queue.removeComponent [LOAD] (line 22)
- self._poiGameObject [LOAD] (line 22)
- queue.createComponent [LOAD] (line 23)
- self._poiGameObject [LOAD] (line 23)
- self.pointID [LOAD] (line 23)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in PoiVehicleComponent.__init__ (line 11)
- IF in PoiVehicleComponent.onDestroy (line 14)
- ATTRIBUTE_ASSIGNMENT in PoiVehicleComponent.onDestroy (line 16)
- IF in PoiVehicleComponent._onAvatarReady (line 20)

## Name references

- super in PoiVehicleComponent.__init__ (line 10)
- PoiVehicleComponent in PoiVehicleComponent.__init__ (line 10)
- self in PoiVehicleComponent.__init__ (line 10)
- self in PoiVehicleComponent.__init__ (line 11)
- False in PoiVehicleComponent.__init__ (line 11)
- self in PoiVehicleComponent.onDestroy (line 14)
- self in PoiVehicleComponent.onDestroy (line 15)
- PoiVehicleStateComponent in PoiVehicleComponent.onDestroy (line 15)
- self in PoiVehicleComponent.onDestroy (line 16)
- True in PoiVehicleComponent.onDestroy (line 16)
- super in PoiVehicleComponent.onDestroy (line 17)
- PoiVehicleComponent in PoiVehicleComponent.onDestroy (line 17)
- self in PoiVehicleComponent.onDestroy (line 17)
- self in PoiVehicleComponent._onAvatarReady (line 20)
- CGF in PoiVehicleComponent._onAvatarReady (line 21)
- self in PoiVehicleComponent._onAvatarReady (line 21)
- queue in PoiVehicleComponent._onAvatarReady (line 22)
- self in PoiVehicleComponent._onAvatarReady (line 22)
- PoiVehicleStateComponent in PoiVehicleComponent._onAvatarReady (line 22)
- queue in PoiVehicleComponent._onAvatarReady (line 23)
- self in PoiVehicleComponent._onAvatarReady (line 23)
- PoiVehicleStateComponent in PoiVehicleComponent._onAvatarReady (line 23)
- self in PoiVehicleComponent._onAvatarReady (line 23)
