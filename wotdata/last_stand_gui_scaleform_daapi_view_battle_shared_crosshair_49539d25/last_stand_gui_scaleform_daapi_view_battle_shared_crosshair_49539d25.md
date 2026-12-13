# last_stand.gui.scaleform.daapi.view.battle.shared.crosshair runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.shared.crosshair
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:31Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "LSCrosshairPanelContainer", 
    "absolute_import", 
    "container", 
    "plugins"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.LSCrosshairPanelContainer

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

### last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.LSCrosshairPanelContainer._getPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.LSCrosshairPanelContainer"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.LSCrosshairPanelContainer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.LSCrosshairPanelContainer._getPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.LSCrosshairPanelContainer — INHERITS → gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair — IMPORTS → last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.container (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.shared.crosshair — IMPORTS → last_stand.gui.scaleform.daapi.view.battle.shared.crosshair.plugins (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:31Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 4 relationships.
