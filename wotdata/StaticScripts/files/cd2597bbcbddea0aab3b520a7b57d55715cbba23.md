# Static script analysis

- Source: scripts/client/gui/battle_control/controllers/area_marker_ctrl.pyc
- Source type: loose
- Package: 
- SHA-1: f0928995b9e5bea42a3a4db1644971aefb23b0c9
- Status: **BYTECODE_DECOMPILED**
- Module: area_marker_ctrl

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _logger — assignment (line 10)
- AreaMarkersController — class (line 12)
  - Bases: BaseMarkerController
- AreaMarkersController.sessionProvider — assignment (line 13)
- AreaMarkersController.__init__ — method (line 15)
  - Arguments: self
- AreaMarkersController.startControl — method (line 21)
  - Arguments: self; battleCtx; arenaVisitor
- AreaMarkersController.stopControl — method (line 26)
  - Arguments: self
- AreaMarkersController.getControllerID — method (line 32)
  - Arguments: self
- AreaMarkersController.getPluginID — method (line 35)
  - Arguments: self
- AreaMarkersController.spaceLoadCompleted — method (line 38)
  - Arguments: self
- AreaMarkersController._tickUpdate — method (line 41)
  - Arguments: self
- AreaMarkersController._tickUpdate.player — assignment (line 43)
- AreaMarkersController._tickUpdate.vehicle — assignment (line 47)
- AreaMarkersController._tickUpdate.observableVehiclePosition — assignment (line 48)
- AreaMarkersController._tickUpdate.distanceToArea — assignment (line 52)
- AreaMarkersController.removeAllMarkers — method (line 61)
  - Arguments: self
- AreaMarkersController.isMarkerActuallyVisible — method (line 65)
  - Arguments: self; marker
- AreaMarkersController.isMarkerActuallyVisible.player — assignment (line 66)
- AreaMarkersController.isMarkerActuallyVisible.vehicle — assignment (line 70)
- AreaMarkersController.isMarkerActuallyVisible.observableVehiclePosition — assignment (line 71)
- AreaMarkersController.isMarkerActuallyVisible.distanceToArea — assignment (line 72)
- AreaMarkersController._isMarkerActuallyVisibleImpl — method (line 75)
  - Arguments: self; marker; distanceToArea
- AreaMarkersController._isMarkerActuallyVisibleImpl.conditionDistance — assignment (line 76)
- AreaMarkersController._isMarkerActuallyVisibleImpl.isHidden — assignment (line 80)

## Imports and inheritance

- area_marker_ctrl -> __future__ (IMPORTS, line 2)
- area_marker_ctrl -> logging (IMPORTS, line 3)
- area_marker_ctrl -> future.utils (IMPORTS, line 4)
- area_marker_ctrl -> BigWorld (IMPORTS, line 5)
- area_marker_ctrl -> helpers (IMPORTS, line 6)
- area_marker_ctrl -> gui.battle_control.battle_constants (IMPORTS, line 7)
- area_marker_ctrl -> skeletons.gui.battle_session (IMPORTS, line 8)
- area_marker_ctrl -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller (IMPORTS, line 9)
- area_marker_ctrl.AreaMarkersController -> BaseMarkerController (INHERITS, line 12)

## Function and method calls

- area_marker_ctrl -> logging.getLogger (line 10)
- AreaMarkersController -> dependency.descriptor (line 13)
- AreaMarkersController.__init__ -> super().__init__ (line 16)
- AreaMarkersController.__init__ -> super (line 16)
- AreaMarkersController.startControl -> self.init (line 24)
- AreaMarkersController.stopControl -> self.stop (line 29)
- AreaMarkersController.spaceLoadCompleted -> self.start (line 39)
- AreaMarkersController._tickUpdate -> super()._tickUpdate (line 42)
- AreaMarkersController._tickUpdate -> super (line 42)
- AreaMarkersController._tickUpdate -> BigWorld.player (line 43)
- AreaMarkersController._tickUpdate -> player.getVehicleAttached (line 47)
- AreaMarkersController._tickUpdate -> viewvalues (line 49)
- AreaMarkersController._tickUpdate -> marker.isEmpty (line 50)
- AreaMarkersController._tickUpdate -> marker.getDistanceToArea (line 52)
- AreaMarkersController._tickUpdate -> self._isMarkerActuallyVisibleImpl (line 53)
- AreaMarkersController._tickUpdate -> marker.setVisible (line 54)
- AreaMarkersController._tickUpdate -> marker.setVisible (line 56)
- AreaMarkersController._tickUpdate -> marker.update (line 57)
- AreaMarkersController._tickUpdate -> int (line 57)
- AreaMarkersController._tickUpdate -> max (line 57)
- AreaMarkersController.removeAllMarkers -> self.removeMarker (line 63)
- AreaMarkersController.isMarkerActuallyVisible -> BigWorld.player (line 66)
- AreaMarkersController.isMarkerActuallyVisible -> player.getVehicleAttached (line 70)
- AreaMarkersController.isMarkerActuallyVisible -> marker.getDistanceToArea (line 72)
- AreaMarkersController.isMarkerActuallyVisible -> self._isMarkerActuallyVisibleImpl (line 73)

## Attribute access

- logging.getLogger [LOAD] (line 10)
- dependency.descriptor [LOAD] (line 13)
- super().__init__ [LOAD] (line 16)
- self._battleCtx [STORE] (line 17)
- self._arenaVisitor [STORE] (line 18)
- self._battleCtx [STORE] (line 22)
- self._arenaVisitor [STORE] (line 23)
- self.init [LOAD] (line 24)
- self._battleCtx [STORE] (line 27)
- self._arenaVisitor [STORE] (line 28)
- self.stop [LOAD] (line 29)
- BATTLE_CTRL_ID.AREA_MARKER [LOAD] (line 33)
- self.start [LOAD] (line 39)
- super()._tickUpdate [LOAD] (line 42)
- BigWorld.player [LOAD] (line 43)
- player.getVehicleAttached [LOAD] (line 47)
- vehicle.position [LOAD] (line 48)
- self._markers [LOAD] (line 49)
- marker.isEmpty [LOAD] (line 50)
- marker.getDistanceToArea [LOAD] (line 52)
- self._isMarkerActuallyVisibleImpl [LOAD] (line 53)
- marker.setVisible [LOAD] (line 54)
- marker.setVisible [LOAD] (line 56)
- self._globalVisibility [LOAD] (line 56)
- marker.update [LOAD] (line 57)
- self.allMarkersID [LOAD] (line 62)
- self.removeMarker [LOAD] (line 63)
- BigWorld.player [LOAD] (line 66)
- player.getVehicleAttached [LOAD] (line 70)
- vehicle.position [LOAD] (line 71)
- marker.getDistanceToArea [LOAD] (line 72)
- self._isMarkerActuallyVisibleImpl [LOAD] (line 73)
- marker.disappearingRadius [LOAD] (line 76)
- marker.reverseDisappearing [LOAD] (line 80)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in AreaMarkersController.__init__ (line 17)
- ATTRIBUTE_ASSIGNMENT in AreaMarkersController.__init__ (line 18)
- RETURN in AreaMarkersController.__init__ (line 19)
- ATTRIBUTE_ASSIGNMENT in AreaMarkersController.startControl (line 22)
- ATTRIBUTE_ASSIGNMENT in AreaMarkersController.startControl (line 23)
- ATTRIBUTE_ASSIGNMENT in AreaMarkersController.stopControl (line 27)
- ATTRIBUTE_ASSIGNMENT in AreaMarkersController.stopControl (line 28)
- RETURN in AreaMarkersController.stopControl (line 30)
- RETURN in AreaMarkersController.getControllerID (line 33)
- RETURN in AreaMarkersController.getPluginID (line 36)
- IF in AreaMarkersController._tickUpdate (line 44)
- RETURN in AreaMarkersController._tickUpdate (line 45)
- FOR in AreaMarkersController._tickUpdate (line 49)
- IF in AreaMarkersController._tickUpdate (line 50)
- IF in AreaMarkersController._tickUpdate (line 53)
- RETURN in AreaMarkersController._tickUpdate (line 59)
- FOR in AreaMarkersController.removeAllMarkers (line 62)
- IF in AreaMarkersController.isMarkerActuallyVisible (line 67)
- RETURN in AreaMarkersController.isMarkerActuallyVisible (line 68)
- RETURN in AreaMarkersController.isMarkerActuallyVisible (line 73)
- IF in AreaMarkersController._isMarkerActuallyVisibleImpl (line 77)
- RETURN in AreaMarkersController._isMarkerActuallyVisibleImpl (line 78)
- RETURN in AreaMarkersController._isMarkerActuallyVisibleImpl (line 81)

## Name references

- logging in area_marker_ctrl (line 10)
- __name__ in area_marker_ctrl (line 10)
- dependency in AreaMarkersController (line 13)
- IBattleSessionProvider in AreaMarkersController (line 13)
- super in AreaMarkersController.__init__ (line 16)
- AreaMarkersController in AreaMarkersController.__init__ (line 16)
- self in AreaMarkersController.__init__ (line 16)
- self in AreaMarkersController.__init__ (line 17)
- None in AreaMarkersController.__init__ (line 17)
- self in AreaMarkersController.__init__ (line 18)
- None in AreaMarkersController.__init__ (line 18)
- self in AreaMarkersController.startControl (line 22)
- battleCtx in AreaMarkersController.startControl (line 22)
- self in AreaMarkersController.startControl (line 23)
- arenaVisitor in AreaMarkersController.startControl (line 23)
- self in AreaMarkersController.startControl (line 24)
- self in AreaMarkersController.stopControl (line 27)
- None in AreaMarkersController.stopControl (line 27)
- self in AreaMarkersController.stopControl (line 28)
- None in AreaMarkersController.stopControl (line 28)
- self in AreaMarkersController.stopControl (line 29)
- BATTLE_CTRL_ID in AreaMarkersController.getControllerID (line 33)
- self in AreaMarkersController.spaceLoadCompleted (line 39)
- super in AreaMarkersController._tickUpdate (line 42)
- AreaMarkersController in AreaMarkersController._tickUpdate (line 42)
- self in AreaMarkersController._tickUpdate (line 42)
- BigWorld in AreaMarkersController._tickUpdate (line 43)
- player in AreaMarkersController._tickUpdate (line 44)
- None in AreaMarkersController._tickUpdate (line 44)
- player in AreaMarkersController._tickUpdate (line 47)
- vehicle in AreaMarkersController._tickUpdate (line 48)
- vehicle in AreaMarkersController._tickUpdate (line 48)
- None in AreaMarkersController._tickUpdate (line 48)
- viewvalues in AreaMarkersController._tickUpdate (line 49)
- self in AreaMarkersController._tickUpdate (line 49)
- marker in AreaMarkersController._tickUpdate (line 50)
- marker in AreaMarkersController._tickUpdate (line 52)
- observableVehiclePosition in AreaMarkersController._tickUpdate (line 52)
- self in AreaMarkersController._tickUpdate (line 53)
- marker in AreaMarkersController._tickUpdate (line 53)
- distanceToArea in AreaMarkersController._tickUpdate (line 53)
- marker in AreaMarkersController._tickUpdate (line 54)
- False in AreaMarkersController._tickUpdate (line 54)
- marker in AreaMarkersController._tickUpdate (line 56)
- self in AreaMarkersController._tickUpdate (line 56)
- marker in AreaMarkersController._tickUpdate (line 57)
- int in AreaMarkersController._tickUpdate (line 57)
- max in AreaMarkersController._tickUpdate (line 57)
- distanceToArea in AreaMarkersController._tickUpdate (line 57)
- self in AreaMarkersController.removeAllMarkers (line 62)
- self in AreaMarkersController.removeAllMarkers (line 63)
- markerID in AreaMarkersController.removeAllMarkers (line 63)
- BigWorld in AreaMarkersController.isMarkerActuallyVisible (line 66)
- player in AreaMarkersController.isMarkerActuallyVisible (line 67)
- None in AreaMarkersController.isMarkerActuallyVisible (line 67)
- False in AreaMarkersController.isMarkerActuallyVisible (line 68)
- player in AreaMarkersController.isMarkerActuallyVisible (line 70)
- vehicle in AreaMarkersController.isMarkerActuallyVisible (line 71)
- vehicle in AreaMarkersController.isMarkerActuallyVisible (line 71)
- None in AreaMarkersController.isMarkerActuallyVisible (line 71)
- marker in AreaMarkersController.isMarkerActuallyVisible (line 72)
- observableVehiclePosition in AreaMarkersController.isMarkerActuallyVisible (line 72)
- self in AreaMarkersController.isMarkerActuallyVisible (line 73)
- marker in AreaMarkersController.isMarkerActuallyVisible (line 73)
- distanceToArea in AreaMarkersController.isMarkerActuallyVisible (line 73)
- marker in AreaMarkersController._isMarkerActuallyVisibleImpl (line 76)
- conditionDistance in AreaMarkersController._isMarkerActuallyVisibleImpl (line 77)
- True in AreaMarkersController._isMarkerActuallyVisibleImpl (line 78)
- distanceToArea in AreaMarkersController._isMarkerActuallyVisibleImpl (line 80)
- None in AreaMarkersController._isMarkerActuallyVisibleImpl (line 80)
- marker in AreaMarkersController._isMarkerActuallyVisibleImpl (line 80)
- conditionDistance in AreaMarkersController._isMarkerActuallyVisibleImpl (line 80)
- distanceToArea in AreaMarkersController._isMarkerActuallyVisibleImpl (line 80)
- conditionDistance in AreaMarkersController._isMarkerActuallyVisibleImpl (line 80)
- distanceToArea in AreaMarkersController._isMarkerActuallyVisibleImpl (line 80)
- isHidden in AreaMarkersController._isMarkerActuallyVisibleImpl (line 81)
