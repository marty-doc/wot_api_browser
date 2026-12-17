# battle_royale.gui.prb_control.entities.regular.squad.action_handler runtime API

- Module: battle_royale.gui.prb_control.entities.regular.squad.action_handler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:06Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### battle_royale.gui.prb_control.entities.regular.squad.action_handler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BattleRoyaleSquadActionsHandler", 
    "SquadActionsHandler", 
    "absolute_import"
  ]
}

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.BattleRoyaleSquadActionsHandler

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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler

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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._checkVehicleAmmo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._getTeamReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._isSquadHavePlayersInBattle

- Kind: method
- Signature: (slotPlayer, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._loadWindow

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._onKickedFromQueue

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._setCreatorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._showInviteSentMessage

- Kind: method
- Signature: (self, accountsToInvite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._updateSquadCtx

- Kind: method
- Signature: (self, initCtx, squadCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._validateUnitState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.execute

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.executeFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.executeInit

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.processInvites

- Kind: method
- Signature: (self, accountsToInvite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.setPlayerInfoChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.setPlayersChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

### battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.setUnitChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.prb_control.entities.regular.squad.action_handler.BattleRoyaleSquadActionsHandler — INHERITS → gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._checkVehicleAmmo (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._getTeamReady (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._goToQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._loadWindow (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._onKickedFromQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._setCreatorReady (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._showInviteSentMessage (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._updateSquadCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler._validateUnitState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.clear (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.execute (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.executeFini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.executeInit (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.exitFromQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.processInvites (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.setPlayerInfoChanged (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.setPlayersChanged (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — DECLARES_METHOD → battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler.setUnitChanged (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.regular.squad.action_handler.SquadActionsHandler — INHERITS → gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:06Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
