# grinch.gui.Scaleform.daapi.view.battle.manager runtime API

- Module: grinch.gui.Scaleform.daapi.view.battle.manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:42Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.battle.manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "AbilityEvent", 
    "CommonMarkerType", 
    "EVENT_BUS_SCOPE", 
    "GrinchMarkersManager", 
    "GrinchVehicleMarkerPlugin", 
    "MarkersManager", 
    "PLAYER_GUI_PROPS", 
    "R", 
    "RageAbilityEvent", 
    "RespawnableVehicleMarkerPlugin", 
    "TurretDeployEvent", 
    "VEHICLE_MARKER", 
    "_OWNED_BOT_NAME_FORMAT", 
    "absolute_import", 
    "backport", 
    "g_eventBus", 
    "getMasterVehicleInfo", 
    "getScoreComponent", 
    "splitVehiclePresentPoints"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.AbilityEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DART_STUN_MARK", 
    "SONAR_MARK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.CommonMarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BASE", 
    "FRONTLINE_BASE", 
    "FRONTLINE_HEADQUARTER", 
    "FRONTLINE_WARNING", 
    "FRONTLINE_WAYPOINT", 
    "LOCATION", 
    "NORMAL", 
    "TARGET_POINT", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchMarkersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "MARKERS_MANAGER_SWF", 
    "_setupPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchMarkersManager._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchMarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_GrinchVehicleMarkerPlugin__onRageVehicleStatusUpdate", 
    "_GrinchVehicleMarkerPlugin__showMark", 
    "_getMarker2dType", 
    "_getMarkerSymbol", 
    "_onCrosshairShow", 
    "_onDartStunShow", 
    "_onTurretDeployUpdated", 
    "_onVehiclePointsUpdated", 
    "_setVehicleInfo", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._GrinchVehicleMarkerPlugin__onRageVehicleStatusUpdate

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._GrinchVehicleMarkerPlugin__showMark

- Kind: method
- Signature: (self, event, methodName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._getMarker2dType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._getMarkerSymbol

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onCrosshairShow

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onDartStunShow

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onTurretDeployUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onVehiclePointsUpdated

- Kind: method
- Signature: (self, vehiclePoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._setVehicleInfo

- Kind: method
- Signature: (self, marker, vInfo, guiProps, nameParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "MARKERS_MANAGER_SWF", 
    "_MarkersManager__addCanvas", 
    "_MarkersManager__createPlugins", 
    "_MarkersManager__destroyPlugins", 
    "_MarkersManager__markerWasHovered", 
    "_MarkersManager__onBattleCommunicationSettingsChanged", 
    "_MarkersManager__removeCanvas", 
    "_MarkersManager__setMarkerDuration", 
    "_MarkersManager__setPlugin", 
    "_createCanvas", 
    "_dispose", 
    "_isMarkerHoveringEnabled", 
    "_populate", 
    "_setupPlugins", 
    "_updateMarkerStickyState", 
    "battleCommunications", 
    "canvas", 
    "createExternalComponent", 
    "createMarker", 
    "destroyMarker", 
    "gameplayLogic", 
    "getCurrentlyAimedAtMarkerIDAndType", 
    "getPlugin", 
    "guiSessionProvider", 
    "invokeMarker", 
    "isIBCEnabled", 
    "isStickyEnabled", 
    "markerIds", 
    "onMarkerBeingHovered", 
    "setActiveCameraAimOffset", 
    "setColorBlindFlag", 
    "setColorsSchemes", 
    "setIsPivotAtCameraForMarkers", 
    "setMarkerActive", 
    "setMarkerBoundCheckEnabled", 
    "setMarkerCullPlanarEnabled", 
    "setMarkerLocationOffset", 
    "setMarkerMatrix", 
    "setMarkerMinScale", 
    "setMarkerObjectInFocus", 
    "setMarkerRenderInfo", 
    "setMarkerSettings", 
    "setMarkerSticky", 
    "setScaleProps", 
    "setShowExInfoFlag", 
    "setablePluginsDict", 
    "startPlugins", 
    "stopPlugins", 
    "updateCameraAimOffset"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent", 
    "gui.Scaleform.daapi.view.meta.VehicleMarkersManagerMeta.VehicleMarkersManagerMeta", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__addCanvas

- Kind: method
- Signature: (self, sessionProvider, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__createPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__destroyPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__markerWasHovered

- Kind: method
- Signature: (self, isHovered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__removeCanvas

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__setMarkerDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__setPlugin

- Kind: method
- Signature: (self, pluginName, startPlugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._createCanvas

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._isMarkerHoveringEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._updateMarkerStickyState

- Kind: method
- Signature: (self, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.canvas

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.createExternalComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.createMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.destroyMarker

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.getCurrentlyAimedAtMarkerIDAndType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.getPlugin

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.invokeMarker

- Kind: method
- Signature: (self, markerID, *signature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.isIBCEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.isStickyEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.markerIds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.onMarkerBeingHovered

- Kind: method
- Signature: (self, isHovered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setActiveCameraAimOffset

- Kind: method
- Signature: (self, aimOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setColorBlindFlag

- Kind: method
- Signature: (self, isColorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setColorsSchemes

- Kind: method
- Signature: (self, defaultSchemes, colorBlindSchemes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setIsPivotAtCameraForMarkers

- Kind: method
- Signature: (self, isPivotAtCamera)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerActive

- Kind: method
- Signature: (self, markerID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerBoundCheckEnabled

- Kind: method
- Signature: (self, markerID, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerCullPlanarEnabled

- Kind: method
- Signature: (self, markerID, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerLocationOffset

- Kind: method
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerMatrix

- Kind: method
- Signature: (self, markerID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerMinScale

- Kind: method
- Signature: (self, markerID, minScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerObjectInFocus

- Kind: method
- Signature: (self, markerID, inFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerRenderInfo

- Kind: method
- Signature: (self, markerID, minScale, bounds, innerBounds, cullDistance, markerBoundsScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerSticky

- Kind: method
- Signature: (self, markerID, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setScaleProps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setShowExInfoFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.startPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.stopPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.updateCameraAimOffset

- Kind: method
- Signature: (self, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.RageAbilityEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "VEHICLE_STATUS_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_restoreMarker", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin._restoreMarker

- Kind: method
- Signature: (self, marker, vProxy, vInfo, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.TurretDeployEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "TURRET_DEPLOY_TIME_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.VEHICLE_MARKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.getMasterVehicleInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.manager.getScoreComponent

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.manager.splitVehiclePresentPoints

- Kind: function
- Signature: (presents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.manager.AbilityEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.CommonMarkerType — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchMarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.GrinchMarkersManager._setupPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchMarkersManager — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._GrinchVehicleMarkerPlugin__onRageVehicleStatusUpdate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._GrinchVehicleMarkerPlugin__showMark (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._getMarker2dType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._getMarkerSymbol (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onCrosshairShow (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onDartStunShow (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onTurretDeployUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onVehiclePointsUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._setVehicleInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__addCanvas (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__createPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__destroyPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__markerWasHovered (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__removeCanvas (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__setMarkerDuration (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__setPlugin (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._createCanvas (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._setupPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._updateMarkerStickyState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.createExternalComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.createMarker (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.destroyMarker (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.getCurrentlyAimedAtMarkerIDAndType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.getPlugin (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.invokeMarker (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.onMarkerBeingHovered (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setActiveCameraAimOffset (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setColorBlindFlag (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setColorsSchemes (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setIsPivotAtCameraForMarkers (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerActive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerBoundCheckEnabled (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerCullPlanarEnabled (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerLocationOffset (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerMatrix (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerMinScale (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerObjectInFocus (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerRenderInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerSticky (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setScaleProps (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setShowExInfoFlag (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.startPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.stopPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.updateCameraAimOffset (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._isMarkerHoveringEnabled (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.canvas (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.isIBCEnabled (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.isStickyEnabled (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.markerIds (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — INHERITS → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — INHERITS → gui.Scaleform.daapi.view.meta.VehicleMarkersManagerMeta.VehicleMarkersManagerMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.RageAbilityEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin._restoreMarker (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.TurretDeployEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:11Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 71 relationships.
