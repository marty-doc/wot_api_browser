# comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager runtime API

- Module: comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:27Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Comp7MarkersManager", 
    "MarkersManager", 
    "absolute_import", 
    "plugins", 
    "poi_plugins"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.Comp7MarkersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_setupPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.Comp7MarkersManager._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.Comp7MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager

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

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__addCanvas

- Kind: method
- Signature: (self, sessionProvider, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__createPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__destroyPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__markerWasHovered

- Kind: method
- Signature: (self, isHovered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__removeCanvas

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__setMarkerDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__setPlugin

- Kind: method
- Signature: (self, pluginName, startPlugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._createCanvas

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._isMarkerHoveringEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._updateMarkerStickyState

- Kind: method
- Signature: (self, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.canvas

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.createExternalComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.createMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.destroyMarker

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.getCurrentlyAimedAtMarkerIDAndType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.getPlugin

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.invokeMarker

- Kind: method
- Signature: (self, markerID, *signature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.isIBCEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.isStickyEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.markerIds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.onMarkerBeingHovered

- Kind: method
- Signature: (self, isHovered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setActiveCameraAimOffset

- Kind: method
- Signature: (self, aimOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setColorBlindFlag

- Kind: method
- Signature: (self, isColorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setColorsSchemes

- Kind: method
- Signature: (self, defaultSchemes, colorBlindSchemes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setIsPivotAtCameraForMarkers

- Kind: method
- Signature: (self, isPivotAtCamera)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerActive

- Kind: method
- Signature: (self, markerID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerBoundCheckEnabled

- Kind: method
- Signature: (self, markerID, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerCullPlanarEnabled

- Kind: method
- Signature: (self, markerID, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerLocationOffset

- Kind: method
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerMatrix

- Kind: method
- Signature: (self, markerID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerMinScale

- Kind: method
- Signature: (self, markerID, minScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerObjectInFocus

- Kind: method
- Signature: (self, markerID, inFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerRenderInfo

- Kind: method
- Signature: (self, markerID, minScale, bounds, innerBounds, cullDistance, markerBoundsScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerSticky

- Kind: method
- Signature: (self, markerID, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setScaleProps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setShowExInfoFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.startPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.stopPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.updateCameraAimOffset

- Kind: method
- Signature: (self, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.Comp7MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.Comp7MarkersManager._setupPlugins (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.Comp7MarkersManager — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__addCanvas (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__createPlugins (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__destroyPlugins (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__markerWasHovered (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__removeCanvas (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__setMarkerDuration (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__setPlugin (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._createCanvas (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._dispose (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._populate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._setupPlugins (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._updateMarkerStickyState (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.createExternalComponent (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.createMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.destroyMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.getCurrentlyAimedAtMarkerIDAndType (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.getPlugin (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.invokeMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.onMarkerBeingHovered (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setActiveCameraAimOffset (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setColorBlindFlag (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setColorsSchemes (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setIsPivotAtCameraForMarkers (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerActive (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerBoundCheckEnabled (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerCullPlanarEnabled (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerLocationOffset (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerMatrix (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerMinScale (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerObjectInFocus (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerRenderInfo (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerSettings (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerSticky (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setScaleProps (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setShowExInfoFlag (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.startPlugins (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.stopPlugins (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.updateCameraAimOffset (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_PROPERTY → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager._isMarkerHoveringEnabled (Runtime property descriptor)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_PROPERTY → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.canvas (Runtime property descriptor)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_PROPERTY → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.isIBCEnabled (Runtime property descriptor)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_PROPERTY → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.isStickyEnabled (Runtime property descriptor)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_PROPERTY → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager.markerIds (Runtime property descriptor)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — INHERITS → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — INHERITS → gui.Scaleform.daapi.view.meta.VehicleMarkersManagerMeta.VehicleMarkersManagerMeta (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager.MarkersManager — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager — IMPORTS → comp7_core.gui.Scaleform.daapi.view.battle.markers2d.plugins (Runtime module namespace reference)
- comp7_core.gui.Scaleform.daapi.view.battle.markers2d.manager — IMPORTS → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:27Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 52 relationships.
