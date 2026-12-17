# fun_random.gui.prb_control.entities.squad.ctx runtime API

- Module: fun_random.gui.prb_control.entities.squad.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:08Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### fun_random.gui.prb_control.entities.squad.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FUNCTIONAL_FLAG", 
    "FunSquadChangeSubModeCtx", 
    "FunSquadSettingsCtx", 
    "PREBATTLE_TYPE", 
    "REQUEST_TYPE", 
    "ReprInjector", 
    "SquadSettingsCtx", 
    "UnitRequestCtx", 
    "absolute_import"
  ]
}

### fun_random.gui.prb_control.entities.squad.ctx.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_FunSquadChangeSubModeCtx__desiredSubModeID", 
    "getCooldown", 
    "getDesiredSubModeID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/ctx.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx.getDesiredSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/ctx.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/ctx.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.ctx.FunSquadSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FunSquadSettingsCtx__desiredSubModeID", 
    "getDesiredSubModeID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx"
  ]
}

### fun_random.gui.prb_control.entities.squad.ctx.FunSquadSettingsCtx.getDesiredSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.FunSquadSettingsCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/ctx.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.ctx.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### fun_random.gui.prb_control.entities.squad.ctx.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CHANGE_FUN_SUB_MODE", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.REQUEST_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.prb_control.entities.squad.ctx.ReprInjector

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

### fun_random.gui.prb_control.entities.squad.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.ReprInjector", 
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

### fun_random.gui.prb_control.entities.squad.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.ReprInjector", 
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

### fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx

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

### fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getAccountsToInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx", 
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

### fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx", 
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

### fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx", 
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

### fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx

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

### fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx", 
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

### fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx", 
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

- fun_random.gui.prb_control.entities.squad.ctx.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx.getCooldown (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx.getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx.getRequestType (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.FunSquadSettingsCtx — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.ctx.FunSquadSettingsCtx.getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.FunSquadSettingsCtx — INHERITS → gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.REQUEST_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.REQUEST_TYPE — INHERITS → gui.prb_control.settings.REQUEST_TYPE (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.ReprInjector — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.ctx.ReprInjector.simple (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.ReprInjector — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.ctx.ReprInjector.withParent (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getCooldown (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx — INHERITS → gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:08Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 20 relationships.
