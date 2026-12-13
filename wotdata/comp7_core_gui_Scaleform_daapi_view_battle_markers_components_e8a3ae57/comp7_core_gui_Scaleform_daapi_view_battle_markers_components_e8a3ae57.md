# comp7_core.gui.Scaleform.daapi.view.battle.markers_components runtime API

- Module: comp7_core.gui.Scaleform.daapi.view.battle.markers_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:21Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "INVALID_TARGET_ID", 
    "IlluminationFlareMinimapMarker", 
    "MinimapMarkerComponent", 
    "absolute_import", 
    "division", 
    "vehicles"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.INVALID_TARGET_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_createMarker", 
    "_deleteMarker", 
    "_equipment", 
    "_setRadius", 
    "_updateRadius"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._createMarker

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._deleteMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._equipment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._setRadius

- Kind: method
- Signature: (self, radius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._updateRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker"
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.MinimapMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.markers_components.MinimapMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.markers_components.MinimapMarkerComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.delayCallback (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.destroy (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer.stopCallback (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._createMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._deleteMarker (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._setRadius (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._updateRadius (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker — DECLARES_PROPERTY → comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker._equipment (Runtime property descriptor)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.IlluminationFlareMinimapMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.MinimapMarkerComponent — DECLARES_PROPERTY → comp7_core.gui.Scaleform.daapi.view.battle.markers_components.MinimapMarkerComponent.maskType (Runtime property descriptor)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components.MinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components — IMPORTS → BigWorld (Runtime module namespace reference)
- comp7_core.gui.Scaleform.daapi.view.battle.markers_components — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:27Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 17 relationships.
