# frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta runtime API

- Module: frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:45Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FrontlineDeploymentMapMeta", 
    "FrontlineMinimapMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setMapDimensionsS"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta.as_setMapDimensionsS

- Kind: method
- Signature: (self, widthPx, heightPx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setMapDimensionsS", 
    "as_setMapShortcutKeyCodeS", 
    "as_setZoomModeS", 
    "as_updateSectorStateStatsS", 
    "onZoomModeChanged"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_setMapDimensionsS

- Kind: method
- Signature: (self, widthPx, heightPx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_setMapShortcutKeyCodeS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_setZoomModeS

- Kind: method
- Signature: (self, mode, modeText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_updateSectorStateStatsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.onZoomModeChanged

- Kind: method
- Signature: (self, change)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta.as_setMapDimensionsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta — INHERITS → frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_setMapDimensionsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_setMapShortcutKeyCodeS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_setZoomModeS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.as_updateSectorStateStatsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta.onZoomModeChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineMinimapMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:59Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
