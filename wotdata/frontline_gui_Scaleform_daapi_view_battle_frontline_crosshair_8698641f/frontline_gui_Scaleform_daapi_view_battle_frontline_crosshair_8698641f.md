# frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:39Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AimDamagePlugin", 
    "CrosshairPanelContainer", 
    "FrontlineAimDamagePlugin", 
    "FrontlineCrosshairPanelContainer", 
    "absolute_import"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_AGGREGATION_COUNT", 
    "_AGGREGATION_DELTA", 
    "_AimDamagePlugin__collectDamageEvent", 
    "_AimDamagePlugin__damageEvents", 
    "_AimDamagePlugin__gunInstallations", 
    "_AimDamagePlugin__hasDamageReferences", 
    "_AimDamagePlugin__highDamageReference", 
    "_AimDamagePlugin__invalidateAimDamage", 
    "_AimDamagePlugin__invalidateCurrentShell", 
    "_AimDamagePlugin__invalidateCurrentVehicle", 
    "_AimDamagePlugin__invalidateDamageReferences", 
    "_AimDamagePlugin__mediumDamageReference", 
    "_AimDamagePlugin__onVehicleFeedbackReceived", 
    "_AimDamagePlugin__shellDamage", 
    "_AimDamagePlugin__updateAimDamageStage", 
    "_AimDamagePlugin__vehicleDamageRate", 
    "_DAMAGE_EVENTS", 
    "_HIGH_DAMAGE_RATE", 
    "_MEDIUM_DAMAGE_RATE", 
    "_invalidateAimDamage", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__collectDamageEvent

- Kind: method
- Signature: (self, index, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateAimDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateCurrentShell

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateCurrentVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateDamageReferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, _, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__updateAimDamageStage

- Kind: method
- Signature: (self, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._invalidateAimDamage

- Kind: method
- Signature: (self, gunInstallationIndex, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "EXTERNAL_FLASH_SETTINGS", 
    "_CrosshairPanelContainer__clearGunMarkers", 
    "_CrosshairPanelContainer__configure", 
    "_CrosshairPanelContainer__exceptionalFadeIn", 
    "_CrosshairPanelContainer__handleRoleHintToggled", 
    "_CrosshairPanelContainer__setGunMarkers", 
    "_CrosshairPanelContainer__toggleFade", 
    "_addPlugins", 
    "_dispose", 
    "_getPlugins", 
    "_populate", 
    "_setSharedLayout", 
    "as_playSound", 
    "clearDistance", 
    "clearMutableDamage", 
    "createExternalComponent", 
    "createGunMarkers", 
    "getDistance", 
    "getPlugins", 
    "getScale", 
    "getViewID", 
    "getZoom", 
    "guiLoader", 
    "invalidateGunMarkers", 
    "sessionProvider", 
    "setDistance", 
    "setGunMarkerColor", 
    "setHasAmmo", 
    "setMutableDamage", 
    "setPosition", 
    "setScale", 
    "setSettings", 
    "setSize", 
    "setViewID", 
    "setZoom", 
    "startPlugins", 
    "stopPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent", 
    "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__clearGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__configure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__exceptionalFadeIn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__handleRoleHintToggled

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__setGunMarkers

- Kind: method
- Signature: (self, gunMarkers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__toggleFade

- Kind: method
- Signature: (self, isFaded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._addPlugins

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._getPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._setSharedLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.as_playSound

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.clearDistance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.clearMutableDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.createExternalComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.createGunMarkers

- Kind: method
- Signature: (self, markersInfo, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getViewID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getZoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.invalidateGunMarkers

- Kind: method
- Signature: (self, markersInfo, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setGunMarkerColor

- Kind: method
- Signature: (self, markerType, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setHasAmmo

- Kind: method
- Signature: (self, hasAmmo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setMutableDamage

- Kind: method
- Signature: (self, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setPosition

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setScale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setSettings

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setViewID

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setZoom

- Kind: method
- Signature: (self, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.startPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.stopPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_FrontlineAimDamagePlugin__onDestructibleEntityFeedbackReceived", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin._FrontlineAimDamagePlugin__onDestructibleEntityFeedbackReceived

- Kind: method
- Signature: (self, eventID, _, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineCrosshairPanelContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineCrosshairPanelContainer._getPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineCrosshairPanelContainer"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__collectDamageEvent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateAimDamage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateCurrentShell (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateCurrentVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateDamageReferences (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__updateAimDamageStage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._invalidateAimDamage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__clearGunMarkers (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__configure (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__exceptionalFadeIn (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__handleRoleHintToggled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__setGunMarkers (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__toggleFade (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._addPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._getPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._setSharedLayout (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.as_playSound (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.clearDistance (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.clearMutableDamage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.createExternalComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.createGunMarkers (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getDistance (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getScale (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getViewID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getZoom (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.invalidateGunMarkers (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setDistance (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setGunMarkerColor (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setHasAmmo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setMutableDamage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setPosition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setScale (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setSettings (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setSize (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setViewID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setZoom (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.startPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.stopPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — INHERITS → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer — INHERITS → gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin._FrontlineAimDamagePlugin__onDestructibleEntityFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineCrosshairPanelContainer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineCrosshairPanelContainer._getPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineCrosshairPanelContainer — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:54Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 53 relationships.
