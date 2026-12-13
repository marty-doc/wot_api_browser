# Static script analysis

- Source: scripts/client/PoiCaptureBlockerComponent.pyc
- Source type: loose
- Package: 
- SHA-1: 4aefff26ee78618f16b415f47d7a60e79f91700e
- Status: **BYTECODE_DECOMPILED**
- Module: PoiCaptureBlockerComponent

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _logger — assignment (line 9)
- PoiCaptureBlockerComponent — class (line 11)
  - Bases: PoiBaseComponent
- PoiCaptureBlockerComponent.onDestroy — method (line 13)
  - Arguments: self
- PoiCaptureBlockerComponent.set_blockReasons — method (line 19)
  - Arguments: self; prev
- PoiCaptureBlockerComponent.set_blockReasons.stateComponent — assignment (line 20)
- PoiCaptureBlockerComponent._onAvatarReady — method (line 24)
  - Arguments: self
- PoiCaptureBlockerComponent._onAvatarReady.blockReasons — assignment (line 26)
- PoiCaptureBlockerComponent._onAvatarReady.stateComponent — assignment (line 27)
- PoiCaptureBlockerComponent._onAvatarReady.queue — assignment (line 31)
- PoiCaptureBlockerComponent.__getBlockReasons — method (line 35)
  - Arguments: self

## Imports and inheritance

- PoiCaptureBlockerComponent -> __future__ (IMPORTS, line 2)
- PoiCaptureBlockerComponent -> logging (IMPORTS, line 3)
- PoiCaptureBlockerComponent -> CGF (IMPORTS, line 4)
- PoiCaptureBlockerComponent -> PoiBaseComponent (IMPORTS, line 5)
- PoiCaptureBlockerComponent -> helpers (IMPORTS, line 6)
- PoiCaptureBlockerComponent -> points_of_interest.components (IMPORTS, line 7)
- PoiCaptureBlockerComponent -> points_of_interest_shared (IMPORTS, line 8)
- PoiCaptureBlockerComponent.PoiCaptureBlockerComponent -> PoiBaseComponent (INHERITS, line 11)

## Function and method calls

- PoiCaptureBlockerComponent -> logging.getLogger (line 9)
- PoiCaptureBlockerComponent.onDestroy -> self._poiGameObject.removeComponent (line 15)
- PoiCaptureBlockerComponent.onDestroy -> super().onDestroy (line 16)
- PoiCaptureBlockerComponent.onDestroy -> super (line 16)
- PoiCaptureBlockerComponent.set_blockReasons -> self._poiGameObject.findWrite (line 20)
- PoiCaptureBlockerComponent.set_blockReasons -> self.__getBlockReasons (line 22)
- PoiCaptureBlockerComponent._onAvatarReady -> self.__getBlockReasons (line 26)
- PoiCaptureBlockerComponent._onAvatarReady -> self._poiGameObject.findWrite (line 27)
- PoiCaptureBlockerComponent._onAvatarReady -> CGF.CommandQueue (line 31)
- PoiCaptureBlockerComponent._onAvatarReady -> queue.createComponent (line 32)
- PoiCaptureBlockerComponent.__getBlockReasons -> tuple (line 36)
- PoiCaptureBlockerComponent.__getBlockReasons -> fixed_dict.getStatusWithTimeInterval (line 36)

## Attribute access

- logging.getLogger [LOAD] (line 9)
- self._poiGameObject [LOAD] (line 14)
- self._poiGameObject.valid [LOAD] (line 14)
- self._poiGameObject [LOAD] (line 14)
- self._poiGameObject.removeComponent [LOAD] (line 15)
- self._poiGameObject [LOAD] (line 15)
- super().onDestroy [LOAD] (line 16)
- self._poiGameObject.findWrite [LOAD] (line 20)
- self._poiGameObject [LOAD] (line 20)
- stateComponent.blockReasons [STORE] (line 22)
- self.__getBlockReasons [LOAD] (line 22)
- self._poiGameObject [LOAD] (line 25)
- self._poiGameObject.valid [LOAD] (line 25)
- self._poiGameObject [LOAD] (line 25)
- self.__getBlockReasons [LOAD] (line 26)
- self._poiGameObject.findWrite [LOAD] (line 27)
- self._poiGameObject [LOAD] (line 27)
- stateComponent.blockReasons [STORE] (line 29)
- CGF.CommandQueue [LOAD] (line 31)
- self.spaceID [LOAD] (line 31)
- queue.createComponent [LOAD] (line 32)
- self._poiGameObject [LOAD] (line 32)
- self.pointID [LOAD] (line 32)
- fixed_dict.getStatusWithTimeInterval [LOAD] (line 36)
- self.blockReasons [LOAD] (line 36)

## Control flow and exception handling

- IF in PoiCaptureBlockerComponent.onDestroy (line 14)
- RETURN in PoiCaptureBlockerComponent.onDestroy (line 17)
- IF in PoiCaptureBlockerComponent.set_blockReasons (line 21)
- ATTRIBUTE_ASSIGNMENT in PoiCaptureBlockerComponent.set_blockReasons (line 22)
- IF in PoiCaptureBlockerComponent._onAvatarReady (line 25)
- IF in PoiCaptureBlockerComponent._onAvatarReady (line 28)
- ATTRIBUTE_ASSIGNMENT in PoiCaptureBlockerComponent._onAvatarReady (line 29)
- RETURN in PoiCaptureBlockerComponent._onAvatarReady (line 30)
- RETURN in PoiCaptureBlockerComponent._onAvatarReady (line 33)
- RETURN in PoiCaptureBlockerComponent.__getBlockReasons (line 36)

## Name references

- logging in PoiCaptureBlockerComponent (line 9)
- __name__ in PoiCaptureBlockerComponent (line 9)
- self in PoiCaptureBlockerComponent.onDestroy (line 14)
- None in PoiCaptureBlockerComponent.onDestroy (line 14)
- self in PoiCaptureBlockerComponent.onDestroy (line 14)
- self in PoiCaptureBlockerComponent.onDestroy (line 15)
- PoiCaptureBlockerStateComponent in PoiCaptureBlockerComponent.onDestroy (line 15)
- super in PoiCaptureBlockerComponent.onDestroy (line 16)
- PoiCaptureBlockerComponent in PoiCaptureBlockerComponent.onDestroy (line 16)
- self in PoiCaptureBlockerComponent.onDestroy (line 16)
- self in PoiCaptureBlockerComponent.set_blockReasons (line 20)
- PoiCaptureBlockerStateComponent in PoiCaptureBlockerComponent.set_blockReasons (line 20)
- stateComponent in PoiCaptureBlockerComponent.set_blockReasons (line 21)
- stateComponent in PoiCaptureBlockerComponent.set_blockReasons (line 22)
- self in PoiCaptureBlockerComponent.set_blockReasons (line 22)
- self in PoiCaptureBlockerComponent._onAvatarReady (line 25)
- None in PoiCaptureBlockerComponent._onAvatarReady (line 25)
- self in PoiCaptureBlockerComponent._onAvatarReady (line 25)
- self in PoiCaptureBlockerComponent._onAvatarReady (line 26)
- self in PoiCaptureBlockerComponent._onAvatarReady (line 27)
- PoiCaptureBlockerStateComponent in PoiCaptureBlockerComponent._onAvatarReady (line 27)
- stateComponent in PoiCaptureBlockerComponent._onAvatarReady (line 28)
- stateComponent in PoiCaptureBlockerComponent._onAvatarReady (line 29)
- blockReasons in PoiCaptureBlockerComponent._onAvatarReady (line 29)
- CGF in PoiCaptureBlockerComponent._onAvatarReady (line 31)
- self in PoiCaptureBlockerComponent._onAvatarReady (line 31)
- queue in PoiCaptureBlockerComponent._onAvatarReady (line 32)
- self in PoiCaptureBlockerComponent._onAvatarReady (line 32)
- PoiCaptureBlockerStateComponent in PoiCaptureBlockerComponent._onAvatarReady (line 32)
- self in PoiCaptureBlockerComponent._onAvatarReady (line 32)
- blockReasons in PoiCaptureBlockerComponent._onAvatarReady (line 32)
- tuple in PoiCaptureBlockerComponent.__getBlockReasons (line 36)
- fixed_dict in PoiCaptureBlockerComponent.__getBlockReasons (line 36)
- reason in PoiCaptureBlockerComponent.__getBlockReasons (line 36)
- PoiBlockReasons in PoiCaptureBlockerComponent.__getBlockReasons (line 36)
- self in PoiCaptureBlockerComponent.__getBlockReasons (line 36)
