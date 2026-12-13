# last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:28Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EquipmentsMarkerPlugin", 
    "LSEquipmentsMarkerPlugin", 
    "absolute_import", 
    "settings"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_EquipmentsMarkerPlugin__callbackIDs", 
    "_EquipmentsMarkerPlugin__clearCallback", 
    "_EquipmentsMarkerPlugin__defaultPostfix", 
    "_EquipmentsMarkerPlugin__finishTime", 
    "_EquipmentsMarkerPlugin__handleCallback", 
    "_EquipmentsMarkerPlugin__onEquipmentMarkerHide", 
    "_EquipmentsMarkerPlugin__onEquipmentMarkerShown", 
    "_EquipmentsMarkerPlugin__setCallback", 
    "_getMarkerLinkage", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__clearCallback

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__handleCallback

- Kind: method
- Signature: (self, item, markerID, finishTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__onEquipmentMarkerHide

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__onEquipmentMarkerShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__setCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._getMarkerLinkage

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.LSEquipmentsMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_EQUIPMENT_MARKER_LINKAGE", 
    "LS_MARKERS", 
    "_getMarkerLinkage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.LSEquipmentsMarkerPlugin._getMarkerLinkage

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.LSEquipmentsMarkerPlugin"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__clearCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__handleCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__onEquipmentMarkerHide (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__onEquipmentMarkerShown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__setCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin._getMarkerLinkage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.EquipmentsMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.LSEquipmentsMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.LSEquipmentsMarkerPlugin._getMarkerLinkage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins.LSEquipmentsMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.equipment_plugins — IMPORTS → gui.Scaleform.daapi.view.battle.shared.markers2d.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:28Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 12 relationships.
