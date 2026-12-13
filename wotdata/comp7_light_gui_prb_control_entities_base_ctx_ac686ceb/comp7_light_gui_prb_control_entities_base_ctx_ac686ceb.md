# comp7_light.gui.prb_control.entities.base.ctx runtime API

- Module: comp7_light.gui.prb_control.entities.base.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:39Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### comp7_light.gui.prb_control.entities.base.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Comp7LightPrbAction", 
    "PrbAction", 
    "ReprInjector", 
    "absolute_import"
  ]
}

### comp7_light.gui.prb_control.entities.base.ctx.Comp7LightPrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getSquadSize"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbAction"
  ]
}

### comp7_light.gui.prb_control.entities.base.ctx.Comp7LightPrbAction.getSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.base.ctx.Comp7LightPrbAction"
}

### comp7_light.gui.prb_control.entities.base.ctx.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.prb_control.entities.base.ctx.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.prb_control.entities.base.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.base.ctx.ReprInjector"
}

### comp7_light.gui.prb_control.entities.base.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.base.ctx.ReprInjector"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.prb_control.entities.base.ctx.Comp7LightPrbAction — DECLARES_METHOD → comp7_light.gui.prb_control.entities.base.ctx.Comp7LightPrbAction.getSquadSize (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.base.ctx.Comp7LightPrbAction — INHERITS → gui.prb_control.entities.base.ctx.PrbAction (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.base.ctx.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.base.ctx.ReprInjector — DECLARES_METHOD → comp7_light.gui.prb_control.entities.base.ctx.ReprInjector.simple (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.base.ctx.ReprInjector — DECLARES_METHOD → comp7_light.gui.prb_control.entities.base.ctx.ReprInjector.withParent (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.base.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:48Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
