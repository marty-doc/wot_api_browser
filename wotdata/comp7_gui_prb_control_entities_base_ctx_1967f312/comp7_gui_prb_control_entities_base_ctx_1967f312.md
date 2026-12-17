# comp7.gui.prb_control.entities.base.ctx runtime API

- Module: comp7.gui.prb_control.entities.base.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:54Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### comp7.gui.prb_control.entities.base.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Comp7PrbAction", 
    "PrbAction", 
    "ReprInjector", 
    "absolute_import"
  ]
}

### comp7.gui.prb_control.entities.base.ctx.Comp7PrbAction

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

### comp7.gui.prb_control.entities.base.ctx.Comp7PrbAction.getSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.base.ctx.Comp7PrbAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/prb_control/entities/base/ctx.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.prb_control.entities.base.ctx.PrbAction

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

### comp7.gui.prb_control.entities.base.ctx.ReprInjector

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

### comp7.gui.prb_control.entities.base.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.base.ctx.ReprInjector", 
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

### comp7.gui.prb_control.entities.base.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.prb_control.entities.base.ctx.ReprInjector", 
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

- comp7.gui.prb_control.entities.base.ctx.Comp7PrbAction — DECLARES_METHOD → comp7.gui.prb_control.entities.base.ctx.Comp7PrbAction.getSquadSize (Runtime class dictionary)
- comp7.gui.prb_control.entities.base.ctx.Comp7PrbAction — INHERITS → gui.prb_control.entities.base.ctx.PrbAction (Runtime class __bases__)
- comp7.gui.prb_control.entities.base.ctx.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.base.ctx.ReprInjector — DECLARES_METHOD → comp7.gui.prb_control.entities.base.ctx.ReprInjector.simple (Runtime class dictionary)
- comp7.gui.prb_control.entities.base.ctx.ReprInjector — DECLARES_METHOD → comp7.gui.prb_control.entities.base.ctx.ReprInjector.withParent (Runtime class dictionary)
- comp7.gui.prb_control.entities.base.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:54Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
