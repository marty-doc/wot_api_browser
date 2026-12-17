# gui.prb_control.factories.UnitFactory runtime API

- Module: gui.prb_control.factories.UnitFactory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:57Z
- Symbols: 261
- Resources: 0

## Runtime symbols

### gui.prb_control.factories.UnitFactory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "CTRL_ENTITY_TYPE", 
    "ControlFactory", 
    "ESportIntroEntity", 
    "ESportIntroEntry", 
    "EventBattleSquadEntity", 
    "EventBattleSquadEntryPoint", 
    "FUNCTIONAL_FLAG", 
    "FunctionalState", 
    "LOG_ERROR", 
    "LeaveUnitCtx", 
    "MapboxSquadEntity", 
    "MapboxSquadEntryPoint", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PlayerDecorator", 
    "PublicBrowserEntity", 
    "PublicBrowserEntryPoint", 
    "PublicEntity", 
    "PublicEntryPoint", 
    "RandomSquadEntity", 
    "RandomSquadEntryPoint", 
    "StrongholdBrowserEntity", 
    "StrongholdBrowserEntryPoint", 
    "StrongholdEntity", 
    "StrongholdEntryPoint", 
    "UnitFactory", 
    "UnitIntroEntity", 
    "_SUPPORTED_BROWSER_BY_TYPE", 
    "_SUPPORTED_INTRO_BY_TYPE", 
    "collectUnitEntity", 
    "collectUnitEntryPoint", 
    "collectUnitEntryPointByType", 
    "prb_getters", 
    "registerUnitEntity", 
    "registerUnitEntryPoint", 
    "registerUnitEntryPointByType"
  ]
}

### gui.prb_control.factories.UnitFactory.CTRL_ENTITY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.factories.UnitFactory.ControlFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_createEntityByType", 
    "_createEntryByAction", 
    "_createEntryByType", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createPlayerInfo", 
    "createStateEntity"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.factories.UnitFactory.ControlFactory._createEntityByType

- Kind: method
- Signature: (cls, entityType, available, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "entityType", 
      "available"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/ControlFactory.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prb_control.factories.UnitFactory.ControlFactory._createEntryByAction

- Kind: method
- Signature: (cls, action, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "action", 
      "available"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/ControlFactory.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ControlFactory._createEntryByType

- Kind: method
- Signature: (cls, entryType, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "entryType", 
      "available"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/ControlFactory.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ControlFactory.createEntity

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/ControlFactory.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ControlFactory.createEntry

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/ControlFactory.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ControlFactory.createEntryByAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/ControlFactory.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ControlFactory.createLeaveCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "entityType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/factories/ControlFactory.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ControlFactory.createPlayerInfo

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/ControlFactory.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ControlFactory.createStateEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ControlFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/ControlFactory.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_loadUnit", 
    "_showWindow", 
    "_unloadUnit", 
    "acceptSearch", 
    "declineSearch", 
    "doAutoSearch", 
    "doSelectAction", 
    "fini", 
    "getSelectedVehicles", 
    "hasLockedState", 
    "init", 
    "initEvents", 
    "resetPlayerState", 
    "setSelectedVehicles"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitIntroEntity"
  ]
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntity._loadUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntity._showWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntity._unloadUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.acceptSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.declineSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.doAutoSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.getSelectedVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "useAll"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.initEvents

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntity.setSelectedVehicles

- Kind: method
- Signature: (self, section, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.ESportIntroEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/entity.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.ESportIntroEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitIntroEntryPoint"
  ]
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_EventBattleSquadEntity__eventBattlesCtrl", 
    "_EventBattleSquadEntity__showDialog", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_goToHangar", 
    "_showUnitActionNames", 
    "fini", 
    "getConfirmDialogMeta", 
    "getLeaderEventEnqueueData", 
    "getQueueType", 
    "init", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._EventBattleSquadEntity__showDialog

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/event/squad/entity.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/event/squad/entity.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/event/squad/entity.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/event/squad/entity.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/event/squad/entity.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity"
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/event/squad/entity.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/event/squad/entity.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.getLeaderEventEnqueueData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/event/squad/entity.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/event/squad/entity.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/event/squad/entity.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.togglePlayerReadyAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntity", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_doCreate", 
    "makeDefCtx", 
    "setKeepCurrentView"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint._doCreate

- Kind: method
- Signature: (self, unitMgr, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgr", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/event/squad/entity.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/event/squad/entity.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint.setKeepCurrentView

- Kind: method
- Signature: (self, keepCurrentView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keepCurrentView"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/event/squad/entity.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.prb_control.factories.UnitFactory.FunctionalState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_FunctionalState__getQueueTypeByPrbType", 
    "ctrlTypeID", 
    "doLeaveToAcceptInvite", 
    "entityTypeID", 
    "funcFlags", 
    "funcState", 
    "hasLockedState", 
    "hasModalEntity", 
    "isInLegacy", 
    "isInPreQueue", 
    "isInSpecialPrebattle", 
    "isInUnit", 
    "isIntroMode", 
    "isNavigationDisabled", 
    "isQueueSelected", 
    "isReadyActionSupported", 
    "rosterType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.factories.UnitFactory.FunctionalState._FunctionalState__getQueueTypeByPrbType

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.FunctionalState.doLeaveToAcceptInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.FunctionalState.isInLegacy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.FunctionalState.isInPreQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.FunctionalState.isInSpecialPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.FunctionalState.isInUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.FunctionalState.isNavigationDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.FunctionalState.isQueueSelected

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.FunctionalState.isReadyActionSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.FunctionalState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.factories.UnitFactory.LeaveUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getCooldown", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.factories.UnitFactory.LeaveUnitCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.LeaveUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.LeaveUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.LeaveUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_MapboxSquadEntity__eventsCache", 
    "_MapboxSquadEntity__lobbyContext", 
    "_MapboxSquadEntity__mapboxCtrl", 
    "_MapboxSquadEntity__onVehicleClientStateChanged", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createRosterSettings", 
    "_createScheduler", 
    "_onInventoryVehiclesUpdated", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_showUnitActionNames", 
    "_vehicleStateCondition", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "getSquadLevelBounds", 
    "init", 
    "isBalancedSquadEnabled", 
    "leave", 
    "squadRestrictions", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity", 
    "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
  ]
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._MapboxSquadEntity__onVehicleClientStateChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._onInventoryVehiclesUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._onServerSettingChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._onUnitMemberVehiclesChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity._vehicleStateCondition

- Kind: method
- Signature: (self, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "v"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.getSquadLevelBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.squadRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity"
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitPlayerRemoved

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playerID", 
      "prevRoleFlags", 
      "nextRoleFlags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitVehicleChanged

- Kind: method
- Signature: (self, dbID, vehInvID, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehInvID", 
      "vehTypeCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_doCreate", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint._doCreate

- Kind: method
- Signature: (self, unitMgr, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgr", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/mapbox/squad/entity.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.factories.UnitFactory.PREBATTLE_TYPE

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

### gui.prb_control.factories.UnitFactory.PlayerDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isCreator", 
    "isReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.factories.UnitFactory.PublicBrowserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "doSelectAction", 
    "fini", 
    "getBrowser", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity"
  ]
}

### gui.prb_control.factories.UnitFactory.PublicBrowserEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicBrowserEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.PublicBrowserEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicBrowserEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.PublicBrowserEntity.getBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicBrowserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.PublicBrowserEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicBrowserEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.PublicBrowserEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntryPoint"
  ]
}

### gui.prb_control.factories.UnitFactory.PublicEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createActionsValidator", 
    "_createRosterSettings", 
    "doSelectAction", 
    "getQueueType", 
    "unit_onUnitPlayerRoleChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportEntity"
  ]
}

### gui.prb_control.factories.UnitFactory.PublicEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.PublicEntity._createRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.PublicEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.PublicEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.PublicEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.PublicEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playerID", 
      "prevRoleFlags", 
      "nextRoleFlags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/e_sport/unit/public/entity.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.PublicEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.e_sport.unit.entity.ESportEntryPoint"
  ]
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createRosterSettings", 
    "_onInventoryVehiclesUpdated", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_vehicleStateCondition", 
    "doAction", 
    "doBattleQueue", 
    "doSelectAction", 
    "eventsCache", 
    "fini", 
    "getQueueType", 
    "getSquadLevelBounds", 
    "init", 
    "isBalancedSquadEnabled", 
    "lobbyContext", 
    "squadRestrictions", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity", 
    "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
  ]
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity._createRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity._onInventoryVehiclesUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity._onServerSettingChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity._onUnitMemberVehiclesChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity._vehicleStateCondition

- Kind: method
- Signature: (self, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "v"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.doBattleQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.getSquadLevelBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.squadRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity"
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitPlayerRemoved

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playerID", 
      "prevRoleFlags", 
      "nextRoleFlags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitVehicleChanged

- Kind: method
- Signature: (self, dbID, vehInvID, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehInvID", 
      "vehTypeCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_doCreate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

### gui.prb_control.factories.UnitFactory.RandomSquadEntryPoint._doCreate

- Kind: method
- Signature: (self, unitMgr, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.RandomSquadEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgr", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_loadUnit", 
    "_unloadUnit", 
    "canKeepMode", 
    "fini", 
    "getPermissions", 
    "init", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitBrowserEntity"
  ]
}

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity._loadUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity._unloadUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdBrowserEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint"
  ]
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 106, 
  "attribute_names": [
    "MATCHMAKING_BATTLE_BUTTON_BATTLE", 
    "MATCHMAKING_BATTLE_BUTTON_SORTIE", 
    "MATCHMAKING_ZERO_TIME_WAITING_FOR_DATA", 
    "SH_REQUEST_COOLDOWN", 
    "_StrongholdEntity__calculatePeripheryTimeHelper", 
    "_StrongholdEntity__cancelMatchmakingTimer", 
    "_StrongholdEntity__checkBattleMode", 
    "_StrongholdEntity__checkStrongholdEvent", 
    "_StrongholdEntity__doClockworkLogic", 
    "_StrongholdEntity__frozenVehiclesReceived", 
    "_StrongholdEntity__frozenVehiclesUpdated", 
    "_StrongholdEntity__gameSession", 
    "_StrongholdEntity__getEventFrozenVehicles", 
    "_StrongholdEntity__isAnyPlayerEquipmentCommander", 
    "_StrongholdEntity__isEquipmentRoleChanged", 
    "_StrongholdEntity__isMatchmakingTimerLoopExist", 
    "_StrongholdEntity__isStrongholdEventEnabled", 
    "_StrongholdEntity__onCommanderChanged", 
    "_StrongholdEntity__onExternalLegionariesMatchingToggle", 
    "_StrongholdEntity__onParentControlNotify", 
    "_StrongholdEntity__onReadyButtonEnabled", 
    "_StrongholdEntity__onStrongholdUpdate", 
    "_StrongholdEntity__onUnfreezeVehicleDialogCallback", 
    "_StrongholdEntity__onUpdateHeader", 
    "_StrongholdEntity__onUpdateReserve", 
    "_StrongholdEntity__onUpdateState", 
    "_StrongholdEntity__onUpdateTimer", 
    "_StrongholdEntity__processResponseMessage", 
    "_StrongholdEntity__unfreezeVehicleRequestCallback", 
    "_StrongholdEntity__updateRosterSettings", 
    "_buildPermissions", 
    "_buildPlayerInfo", 
    "_buildStats", 
    "_convertUTCStructToLocalTimestamp", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createRosterSettings", 
    "_getClanMembers", 
    "_getCurrentUTCTime", 
    "_getRequestHandlers", 
    "_getRequestProcessor", 
    "_getUnitRevision", 
    "_hasInArenaMembers", 
    "_isInQueue", 
    "_isPlayerInSlot", 
    "_onPlayersMatchingDataUpdated", 
    "_showUnitActionNames", 
    "_updateMatchmakingTimer", 
    "animationNotAvailable", 
    "assign", 
    "canKeepMode", 
    "canPlayerDoAction", 
    "canShowMaintenance", 
    "canShowStrongholdsBattleQueue", 
    "changeOpened", 
    "doBattleQueue", 
    "doSelectAction", 
    "exitFromPlayersMatchingMode", 
    "fini", 
    "forceTimerEvent", 
    "getCandidates", 
    "getConfirmDialogMeta", 
    "getEventFrozenVehicles", 
    "getIsStrongholdEventEnabled", 
    "getMatchmakingInfo", 
    "getQueueType", 
    "getRosterSettings", 
    "getSecondsCountInPlayersMatching", 
    "getSlotFilters", 
    "getSlotsInPlayersMatching", 
    "getStrongholdSettings", 
    "hasEventFrozenVehicles", 
    "hasLockedState", 
    "inPlayersMatchingMode", 
    "init", 
    "initEvents", 
    "isFirstBattle", 
    "isPlayerJoined", 
    "isPlayersMatchingAvailable", 
    "isSortie", 
    "isStrongholdSettingsValid", 
    "isStrongholdUnitFreezed", 
    "isStrongholdUnitWaitingForData", 
    "leave", 
    "onUnfreezeVehicleInSlot", 
    "onUnitErrorReceived", 
    "onUnitNotifyReceived", 
    "onUnitResponseReceived", 
    "rejoin", 
    "request", 
    "requestMaintenanceUpdate", 
    "requestSlotVehicleFilters", 
    "requestUpdateStronghold", 
    "setEquipmentCommander", 
    "setReserve", 
    "setVehicleTypeFilter", 
    "setVehiclesFilter", 
    "stopPlayersMatching", 
    "strongholdDataChanged", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitFlagsChanged", 
    "unit_onUnitMembersListChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unsetReserve", 
    "updateStrongholdData"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__calculatePeripheryTimeHelper

- Kind: method
- Signature: (self, baseTimeUTC)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "baseTimeUTC"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__cancelMatchmakingTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__checkBattleMode

- Kind: method
- Signature: (self, header, isFirstBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "header", 
      "isFirstBattle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__checkStrongholdEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__doClockworkLogic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "regularMode", 
      "invokeListeners", 
      "forceUpdateBuildings", 
      "returnMatchingButtonIsInactive", 
      "returnMatchmakerNextTick"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False", 
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__frozenVehiclesReceived

- Kind: method
- Signature: (self, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__frozenVehiclesUpdated

- Kind: method
- Signature: (self, updatedSpaIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updatedSpaIDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__getEventFrozenVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isAnyPlayerEquipmentCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isEquipmentRoleChanged

- Kind: method
- Signature: (left, right)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "left", 
      "right"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isMatchmakingTimerLoopExist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isStrongholdEventEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onCommanderChanged

- Kind: method
- Signature: (self, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onExternalLegionariesMatchingToggle

- Kind: method
- Signature: (self, inExternalLegionariesMatching)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inExternalLegionariesMatching"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onParentControlNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onReadyButtonEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onStrongholdUpdate

- Kind: method
- Signature: (self, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUnfreezeVehicleDialogCallback

- Kind: method
- Signature: (self, result, playerSpaID, vehicleCD, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "result", 
      "playerSpaID", 
      "vehicleCD", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__processResponseMessage

- Kind: method
- Signature: (self, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__unfreezeVehicleRequestCallback

- Kind: method
- Signature: (self, response, playerSpaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "response", 
      "playerSpaID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__updateRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._buildPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "roles", 
      "flags", 
      "isCurrentPlayer", 
      "isPlayerReady", 
      "hasLockedState"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._buildPlayerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "unit", 
      "dbID", 
      "slotIdx", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1070, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._buildStats

- Kind: method
- Signature: (self, unitMgrID, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "unit"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1091, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._convertUTCStructToLocalTimestamp

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "val"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._createRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._getClanMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1017, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._getCurrentUTCTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._getRequestHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._getRequestProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._getUnitRevision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._hasInArenaMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._isPlayerInSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._onPlayersMatchingDataUpdated

- Kind: method
- Signature: (self, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity"
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity._updateMatchmakingTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.animationNotAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.canPlayerDoAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.canShowMaintenance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.canShowStrongholdsBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.changeOpened

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.doBattleQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.exitFromPlayersMatchingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.forceTimerEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getCandidates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getEventFrozenVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getIsStrongholdEventEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getMatchmakingInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getSecondsCountInPlayersMatching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getSlotFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getSlotsInPlayersMatching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.getStrongholdSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.hasEventFrozenVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.inPlayersMatchingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 836, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.initEvents

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.isFirstBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.isPlayerJoined

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.isPlayersMatchingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.isSortie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.isStrongholdSettingsValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.isStrongholdUnitFreezed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.isStrongholdUnitWaitingForData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnfreezeVehicleInSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "parent"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnitErrorReceived

- Kind: method
- Signature: (self, requestID, unitMgrID, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "requestID", 
      "unitMgrID", 
      "errorCode", 
      "errorString"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnitNotifyReceived

- Kind: method
- Signature: (self, unitMgrID, notifyCode, notifyString, argsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "notifyCode", 
      "notifyString", 
      "argsList"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnitResponseReceived

- Kind: method
- Signature: (self, requestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.requestMaintenanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.requestSlotVehicleFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.requestUpdateStronghold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.setEquipmentCommander

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.setReserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.setVehicleTypeFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.setVehiclesFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.stopPlayersMatching

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.strongholdDataChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitExtraChanged

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extras"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitFlagsChanged

- Kind: method
- Signature: (self, prevFlags, nextFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevFlags", 
      "nextFlags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitPlayerRemoved

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playerID", 
      "prevRoleFlags", 
      "nextRoleFlags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.unsetReserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntity.updateStrongholdData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_StrongholdEntryPoint__cancelProcessingTimeout", 
    "_StrongholdEntryPoint__clear", 
    "_StrongholdEntryPoint__ctxProcessingTimeout", 
    "_StrongholdEntryPoint__startProcessingCtx", 
    "create", 
    "join", 
    "onUnitJoined"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__cancelProcessingTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__ctxProcessingTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__startProcessingCtx

- Kind: method
- Signature: (self, ctx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.StrongholdEntryPoint.onUnitJoined

- Kind: method
- Signature: (self, unitMgrID, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.StrongholdEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/stronghold/unit/entity.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.UnitFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_UnitFactory__createByAccountState", 
    "_UnitFactory__createByFlags", 
    "_UnitFactory__createByPrbType", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createPlayerInfo", 
    "createStateEntity"
  ], 
  "bases": [
    "gui.prb_control.factories.ControlFactory.ControlFactory"
  ]
}

### gui.prb_control.factories.UnitFactory.UnitFactory._UnitFactory__createByAccountState

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/UnitFactory.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.UnitFactory._UnitFactory__createByFlags

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/UnitFactory.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.UnitFactory._UnitFactory__createByPrbType

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/UnitFactory.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.UnitFactory.createEntity

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/UnitFactory.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.UnitFactory.createEntry

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/UnitFactory.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.UnitFactory.createEntryByAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/UnitFactory.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.UnitFactory.createLeaveCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "entityType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/factories/UnitFactory.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.UnitFactory.createPlayerInfo

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/UnitFactory.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.UnitFactory.createStateEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.UnitFactory.UnitFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/UnitFactory.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.UnitIntroEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitIntroEntity"
  ]
}

### gui.prb_control.factories.UnitFactory.collectUnitEntity

- Kind: function
- Signature: (pbrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pbrType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.collectUnitEntryPoint

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.collectUnitEntryPointByType

- Kind: function
- Signature: (pbrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pbrType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.registerUnitEntity

- Kind: function
- Signature: (pbrType, entityCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pbrType", 
      "entityCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.registerUnitEntryPoint

- Kind: function
- Signature: (actionName, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionName", 
      "entryPointCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.UnitFactory.registerUnitEntryPointByType

- Kind: function
- Signature: (pbrType, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pbrType", 
      "entryPointCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 315, 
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

- gui.prb_control.factories.UnitFactory.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ControlFactory._createEntityByType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ControlFactory._createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ControlFactory._createEntryByType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ControlFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ControlFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ControlFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ControlFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ControlFactory.createPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ControlFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ControlFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ESportIntroEntity._loadUnit (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ESportIntroEntity._showWindow (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ESportIntroEntity._unloadUnit (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ESportIntroEntity.acceptSearch (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ESportIntroEntity.declineSearch (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ESportIntroEntity.doAutoSearch (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ESportIntroEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ESportIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ESportIntroEntity.getSelectedVehicles (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ESportIntroEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ESportIntroEntity.init (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ESportIntroEntity.initEvents (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ESportIntroEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.ESportIntroEntity.setSelectedVehicles (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.ESportIntroEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitIntroEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.ESportIntroEntry — INHERITS → gui.prb_control.entities.base.unit.entity.UnitIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._EventBattleSquadEntity__showDialog (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.getLeaderEventEnqueueData (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.init (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.EventBattleSquadEntity.togglePlayerReadyAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity — DECLARES_PROPERTY → gui.prb_control.factories.UnitFactory.EventBattleSquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntity — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint.setKeepCurrentView (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.EventBattleSquadEntryPoint — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.FunctionalState._FunctionalState__getQueueTypeByPrbType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.FunctionalState.doLeaveToAcceptInvite (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.FunctionalState.isInLegacy (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.FunctionalState.isInPreQueue (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.FunctionalState.isInSpecialPrebattle (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.FunctionalState.isInUnit (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.FunctionalState.isNavigationDisabled (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.FunctionalState.isQueueSelected (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.FunctionalState.isReadyActionSupported (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.FunctionalState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.LeaveUnitCtx — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.LeaveUnitCtx.getCooldown (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.LeaveUnitCtx — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.LeaveUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.LeaveUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity._MapboxSquadEntity__onVehicleClientStateChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity._onServerSettingChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity._vehicleStateCondition (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity.getSquadLevelBounds (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity.init (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_PROPERTY → gui.prb_control.factories.UnitFactory.MapboxSquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — DECLARES_PROPERTY → gui.prb_control.factories.UnitFactory.MapboxSquadEntity.squadRestrictions (Runtime property descriptor)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntity — INHERITS → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.MapboxSquadEntryPoint — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.PlayerDecorator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.PublicBrowserEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.PublicBrowserEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicBrowserEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.PublicBrowserEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicBrowserEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.PublicBrowserEntity.getBrowser (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicBrowserEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.PublicBrowserEntity.init (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicBrowserEntity — INHERITS → gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.PublicBrowserEntryPoint — INHERITS → gui.prb_control.entities.e_sport.unit.entity.ESportBrowserEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.PublicEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.PublicEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.PublicEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.PublicEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.PublicEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.PublicEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.PublicEntity — INHERITS → gui.prb_control.entities.e_sport.unit.entity.ESportEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.PublicEntryPoint — INHERITS → gui.prb_control.entities.e_sport.unit.entity.ESportEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity._onServerSettingChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity._vehicleStateCondition (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity.doAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity.doBattleQueue (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity.getSquadLevelBounds (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity.init (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — DECLARES_PROPERTY → gui.prb_control.factories.UnitFactory.RandomSquadEntity.squadRestrictions (Runtime property descriptor)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.RandomSquadEntity — INHERITS → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.RandomSquadEntryPoint — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.RandomSquadEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.RandomSquadEntryPoint — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity._loadUnit (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity._unloadUnit (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.init (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitBrowserEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.StrongholdBrowserEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity.UnitBrowserEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__calculatePeripheryTimeHelper (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__cancelMatchmakingTimer (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__checkBattleMode (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__checkStrongholdEvent (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__doClockworkLogic (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__frozenVehiclesReceived (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__frozenVehiclesUpdated (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__getEventFrozenVehicles (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isAnyPlayerEquipmentCommander (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isEquipmentRoleChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isMatchmakingTimerLoopExist (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__isStrongholdEventEnabled (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onCommanderChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onExternalLegionariesMatchingToggle (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onParentControlNotify (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onReadyButtonEnabled (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onStrongholdUpdate (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUnfreezeVehicleDialogCallback (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateHeader (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateReserve (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateState (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__onUpdateTimer (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__processResponseMessage (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__unfreezeVehicleRequestCallback (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._StrongholdEntity__updateRosterSettings (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._buildPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._buildStats (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._convertUTCStructToLocalTimestamp (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._getClanMembers (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._getCurrentUTCTime (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._getRequestHandlers (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._getRequestProcessor (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._getUnitRevision (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._hasInArenaMembers (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._isInQueue (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._isPlayerInSlot (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._onPlayersMatchingDataUpdated (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity._updateMatchmakingTimer (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.animationNotAvailable (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.assign (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.canShowMaintenance (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.canShowStrongholdsBattleQueue (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.changeOpened (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.doBattleQueue (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.exitFromPlayersMatchingMode (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.forceTimerEvent (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.getCandidates (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.getEventFrozenVehicles (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.getIsStrongholdEventEnabled (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.getMatchmakingInfo (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.getRosterSettings (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.getSecondsCountInPlayersMatching (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.getSlotFilters (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.getSlotsInPlayersMatching (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.getStrongholdSettings (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.hasEventFrozenVehicles (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.inPlayersMatchingMode (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.init (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.initEvents (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.isFirstBattle (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.isPlayersMatchingAvailable (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.isSortie (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.isStrongholdSettingsValid (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.isStrongholdUnitFreezed (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.isStrongholdUnitWaitingForData (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnfreezeVehicleInSlot (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnitErrorReceived (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnitNotifyReceived (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.onUnitResponseReceived (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.rejoin (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.request (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.requestMaintenanceUpdate (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.requestSlotVehicleFilters (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.requestUpdateStronghold (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.setEquipmentCommander (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.setReserve (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.setVehicleTypeFilter (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.setVehiclesFilter (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.stopPlayersMatching (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.strongholdDataChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitFlagsChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitMembersListChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.unsetReserve (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntity.updateStrongholdData (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — DECLARES_PROPERTY → gui.prb_control.factories.UnitFactory.StrongholdEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.factories.UnitFactory.StrongholdEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__cancelProcessingTimeout (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__clear (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__ctxProcessingTimeout (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntryPoint._StrongholdEntryPoint__startProcessingCtx (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntryPoint.create (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntryPoint.join (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.StrongholdEntryPoint.onUnitJoined (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.StrongholdEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.UnitFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.UnitFactory._UnitFactory__createByAccountState (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.UnitFactory._UnitFactory__createByFlags (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.UnitFactory._UnitFactory__createByPrbType (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.UnitFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.UnitFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.UnitFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.UnitFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.UnitFactory.createPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory — DECLARES_METHOD → gui.prb_control.factories.UnitFactory.UnitFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.UnitFactory.UnitFactory — INHERITS → gui.prb_control.factories.ControlFactory.ControlFactory (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory.UnitIntroEntity — INHERITS → gui.prb_control.entities.base.unit.entity._UnitIntroEntity (Runtime class __bases__)
- gui.prb_control.factories.UnitFactory — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:57Z | runtime_introspection | Read-only REPL inventory: 261 symbols and 255 relationships.
