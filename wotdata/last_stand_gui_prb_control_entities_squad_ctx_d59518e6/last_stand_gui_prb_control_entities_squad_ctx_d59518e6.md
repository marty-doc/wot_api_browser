# last_stand.gui.prb_control.entities.squad.ctx runtime API

- Module: last_stand.gui.prb_control.entities.squad.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:30Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### last_stand.gui.prb_control.entities.squad.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FUNCTIONAL_FLAG", 
    "LastStandSquadSettingsCtx", 
    "PREBATTLE_TYPE", 
    "ReprInjector", 
    "SetDifficultyLevelUnitCtx", 
    "SquadSettingsCtx", 
    "UnitRequestCtx", 
    "absolute_import"
  ]
}

### last_stand.gui.prb_control.entities.squad.ctx.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.prb_control.entities.squad.ctx.LastStandSquadSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_arenaUniqueID", 
    "getArenaUniqueID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx"
  ]
}

### last_stand.gui.prb_control.entities.squad.ctx.LastStandSquadSettingsCtx.getArenaUniqueID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.LastStandSquadSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/ctx.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.ctx.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.prb_control.entities.squad.ctx.ReprInjector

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

### last_stand.gui.prb_control.entities.squad.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.ReprInjector", 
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

### last_stand.gui.prb_control.entities.squad.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.ReprInjector", 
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

### last_stand.gui.prb_control.entities.squad.ctx.SetDifficultyLevelUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_queueType", 
    "getQueueType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### last_stand.gui.prb_control.entities.squad.ctx.SetDifficultyLevelUnitCtx.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.SetDifficultyLevelUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/ctx.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SquadSettingsCtx__accountsToInvite", 
    "getAccountsToInvite", 
    "getID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getAccountsToInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/ctx.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/ctx.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/ctx.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getCooldown", 
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

### last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.prb_control.entities.squad.ctx.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.LastStandSquadSettingsCtx — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.ctx.LastStandSquadSettingsCtx.getArenaUniqueID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.LastStandSquadSettingsCtx — INHERITS → gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.ReprInjector — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.ctx.ReprInjector.simple (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.ReprInjector — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.ctx.ReprInjector.withParent (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.SetDifficultyLevelUnitCtx — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.ctx.SetDifficultyLevelUnitCtx.getQueueType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.SetDifficultyLevelUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getCooldown (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx — INHERITS → gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:30Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 18 relationships.
