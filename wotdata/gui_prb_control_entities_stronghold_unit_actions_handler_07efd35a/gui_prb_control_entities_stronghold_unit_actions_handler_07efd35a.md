# gui.prb_control.entities.stronghold.unit.actions_handler runtime API

- Module: gui.prb_control.entities.stronghold.unit.actions_handler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:42Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.stronghold.unit.actions_handler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BattleQueueUnitCtx", 
    "StopPlayersMatchingBaseExternalUnitCtx", 
    "StrongholdActionsHandler", 
    "UnitActionsHandler", 
    "g_eventDispatcher"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleQueueUnitCtx__isActionStartBattle", 
    "getDemoArenaTypeID", 
    "getGamePlayMask", 
    "getRequestType", 
    "mmData", 
    "selectVehInvID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx.getDemoArenaTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx.getGamePlayMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_handler.StopPlayersMatchingBaseExternalUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_handler.StopPlayersMatchingBaseExternalUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.StopPlayersMatchingBaseExternalUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_ctx.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_canDoAutoSearch", 
    "_sendBattleQueueRequest", 
    "exitFromPlayersMatchingMode", 
    "exitFromQueue", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler._canDoAutoSearch

- Kind: method
- Signature: (self, unit, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unit", 
      "stats"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/actions_handler.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler._sendBattleQueueRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vInvID", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/actions_handler.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler.exitFromPlayersMatchingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/actions_handler.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/actions_handler.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler.showGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/actions_handler.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_canDoAutoSearch", 
    "execute", 
    "executeFini", 
    "executeInit"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
  ]
}

### gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler._canDoAutoSearch

- Kind: method
- Signature: (self, unit, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unit", 
      "stats"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_handler.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler.execute

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler.executeFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_handler.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler.executeInit

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/actions_handler.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.stronghold.unit.actions_handler.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx.getDemoArenaTypeID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx.getGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_handler.StopPlayersMatchingBaseExternalUnitCtx — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_handler.StopPlayersMatchingBaseExternalUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.StopPlayersMatchingBaseExternalUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler._canDoAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler._sendBattleQueueRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler.exitFromPlayersMatchingMode (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler.showGUI (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler — INHERITS → gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler._canDoAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler — INHERITS → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_handler — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:42Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 18 relationships.
