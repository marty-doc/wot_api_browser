# gui.prb_control.entities.random.squad.actions_handler runtime API

- Module: gui.prb_control.entities.random.squad.actions_handler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:34Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.random.squad.actions_handler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AsyncReturn", 
    "BalancedSquadActionsHandler", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "R", 
    "RandomSquadActionsHandler", 
    "SquadActionsHandler", 
    "g_currentVehicle", 
    "showPlatoonWarningDialog", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.prb_control.entities.random.squad.actions_handler.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_isSquadHavePlayersInBattle", 
    "_validateUnitState"
  ], 
  "bases": [
    "gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler"
  ]
}

### gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler._isSquadHavePlayersInBattle

- Kind: method
- Signature: (slotPlayer, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slotPlayer", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/actions_handler.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler._validateUnitState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler", 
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

### gui.prb_control.entities.random.squad.actions_handler.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.entities.random.squad.actions_handler.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
  ]
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_checkVehicleAmmo", 
    "_getTeamReady", 
    "_goToQueueUI", 
    "_isSquadHavePlayersInBattle", 
    "_loadWindow", 
    "_onKickedFromQueue", 
    "_setCreatorReady", 
    "_showInviteSentMessage", 
    "_updateSquadCtx", 
    "_validateUnitState", 
    "clear", 
    "execute", 
    "executeFini", 
    "executeInit", 
    "exitFromQueue", 
    "processInvites", 
    "setPlayerInfoChanged", 
    "setPlayersChanged", 
    "setUnitChanged", 
    "usersStorage"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
  ]
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._checkVehicleAmmo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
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

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._getTeamReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._isSquadHavePlayersInBattle

- Kind: method
- Signature: (slotPlayer, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slotPlayer", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._loadWindow

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._onKickedFromQueue

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._setCreatorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._showInviteSentMessage

- Kind: method
- Signature: (self, accountsToInvite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountsToInvite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._updateSquadCtx

- Kind: method
- Signature: (self, initCtx, squadCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "initCtx", 
      "squadCtx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._validateUnitState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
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

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.execute

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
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

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.executeFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.executeInit

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.processInvites

- Kind: method
- Signature: (self, accountsToInvite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountsToInvite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.setPlayerInfoChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.setPlayersChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.setUnitChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadHangar"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/actions_handler.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.prb_control.entities.random.squad.actions_handler.showPlatoonWarningDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

### gui.prb_control.entities.random.squad.actions_handler.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.random.squad.actions_handler.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.prb_control.entities.random.squad.actions_handler.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler._validateUnitState (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler — INHERITS → gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler — INHERITS → gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._checkVehicleAmmo (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._getTeamReady (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._loadWindow (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._setCreatorReady (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._showInviteSentMessage (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._updateSquadCtx (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._validateUnitState (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.clear (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.processInvites (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.setPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.setPlayersChanged (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.setUnitChanged (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler — INHERITS → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.random.squad.actions_handler — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:34Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 26 relationships.
