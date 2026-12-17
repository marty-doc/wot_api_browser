# comp7_light.gui.prb_control.entities.base.ctx runtime API

- Module: comp7_light.gui.prb_control.entities.base.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:22Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### comp7_light.gui.prb_control.entities.base.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 1, 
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
  "owner_class": "comp7_light.gui.prb_control.entities.base.ctx.Comp7LightPrbAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/base/ctx.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.base.ctx.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 2, 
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
  "owner_class": "comp7_light.gui.prb_control.entities.base.ctx.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.base.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.base.ctx.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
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

- 2026-12-17T11:59:22Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
