# comp7_light.gui.prb_control.entities.squad.entity runtime API

- Module: comp7_light.gui.prb_control.entities.squad.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:25Z
- Symbols: 129
- Resources: 0

## Runtime symbols

### comp7_light.gui.prb_control.entities.squad.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "Comp7LightPrbAction", 
    "Comp7LightRosterSettings", 
    "Comp7LightScheduler", 
    "Comp7LightSquadActionsHandler", 
    "Comp7LightSquadActionsValidator", 
    "Comp7LightSquadEntity", 
    "Comp7LightSquadEntryPoint", 
    "Comp7LightVehiclesWatcher", 
    "Comp7LightViewPresenter", 
    "DynamicRosterSettings", 
    "FUNCTIONAL_FLAG", 
    "IComp7LightController", 
    "IItemsCache", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "REQ_CRITERIA", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "SquadSettingsCtx", 
    "absolute_import", 
    "dependency", 
    "g_currentPreviewVehicle", 
    "g_prbCtrlEvents", 
    "json", 
    "prequeue_storage_getter", 
    "viewvalues"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightPrbAction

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

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightPrbAction.getSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightPrbAction", 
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

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_extractSettings", 
    "updateSettings"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.DynamicRosterSettings"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings._extractSettings

- Kind: method
- Signature: (self, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings.updateSettings

- Kind: method
- Signature: (self, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7LightScheduler__checkLeave", 
    "_Comp7LightScheduler__comp7LightController", 
    "_Comp7LightScheduler__doLeave", 
    "_Comp7LightScheduler__update", 
    "fini", 
    "init", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler._Comp7LightScheduler__checkLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/scheduler.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler._Comp7LightScheduler__doLeave

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler", 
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

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler._Comp7LightScheduler__update

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/scheduler.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/scheduler.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/scheduler.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler"
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsHandler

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

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createPlayerValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator._createPlayerValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7LightSquadEntity__comp7LightController", 
    "_Comp7LightSquadEntity__itemsCache", 
    "_Comp7LightSquadEntity__onPreviewVehicleSelected", 
    "_Comp7LightSquadEntity__onVehicleClientStateChanged", 
    "_buildStats", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createRosterSettings", 
    "_createScheduler", 
    "_showUnitActionNames", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "init", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._Comp7LightSquadEntity__onPreviewVehicleSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._Comp7LightSquadEntity__onVehicleClientStateChanged

- Kind: method
- Signature: (self, intCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._buildStats

- Kind: method
- Signature: (self, unitMgrID, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "unit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity"
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7LightSquadEntryPoint__comp7LightController", 
    "_doCreate", 
    "configure", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint._doCreate

- Kind: method
- Signature: (self, unitMgr, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint.configure

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_Comp7LightVehiclesWatcher__comp7LightController", 
    "_Comp7LightVehiclesWatcher__itemsCache", 
    "_Comp7LightVehiclesWatcher__lobbyContext", 
    "_Comp7LightVehiclesWatcher__onServerSettingsChanged", 
    "_getAllowedVehicleTypes", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._Comp7LightVehiclesWatcher__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._getAllowedVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/pre_queue/vehicles_watcher.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onClear"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/pre_queue/vehicles_watcher.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._getValidLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/pre_queue/vehicles_watcher.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/pre_queue/vehicles_watcher.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/pre_queue/vehicles_watcher.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_Comp7LightViewPresenter__app", 
    "_Comp7LightViewPresenter__comp7LightCtrl", 
    "_Comp7LightViewPresenter__isHangarViewLoaded", 
    "_Comp7LightViewPresenter__isViewShown", 
    "_Comp7LightViewPresenter__onViewLoaded", 
    "_Comp7LightViewPresenter__settingsCore", 
    "_Comp7LightViewPresenter__showView", 
    "_Comp7LightViewPresenter__subscribe", 
    "_Comp7LightViewPresenter__unsubscribe", 
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter"
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isHangarViewLoaded

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isViewShown

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__onViewLoaded

- Kind: method
- Signature: (self, view, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__showView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/entities/comp7_light_prb_helpers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.DynamicRosterSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_extractSettings"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.UnitRosterSettings"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.DynamicRosterSettings._extractSettings

- Kind: method
- Signature: (self, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.DynamicRosterSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unit"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/unit_items.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IItemsCache"
}

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IItemsCache"
}

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IItemsCache"
}

### comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_SquadEntity__appLoader", 
    "_SquadEntity__clearCustomVehicleStates", 
    "_SquadEntity__resourceSplitter", 
    "_SquadEntity__showDefaultDialog", 
    "_buildPermissions", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_showUnitActionNames", 
    "_updateVehicleState", 
    "_vehicleStateCondition", 
    "canKeepMode", 
    "doSelectAction", 
    "fini", 
    "getSquadLevelBounds", 
    "hasLockedState", 
    "init", 
    "invalidateVehicleStates", 
    "isBalancedSquadEnabled", 
    "loadHangar", 
    "rejoin", 
    "setVehicle", 
    "showDialog", 
    "unit_onUnitRosterChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Kind: method
- Signature: (self, resourceStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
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
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState

- Kind: method
- Signature: (self, vehicle, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition

- Kind: method
- Signature: (self, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "v"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "meta", 
      "callback", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "join", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx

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

### comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getAccountsToInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx", 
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

### comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx", 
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

### comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx", 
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

### comp7_light.gui.prb_control.entities.squad.entity.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### comp7_light.gui.prb_control.entities.squad.entity.prequeue_storage_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

### comp7_light.gui.prb_control.entities.squad.entity.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightPrbAction — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightPrbAction.getSquadSize (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightPrbAction — INHERITS → gui.prb_control.entities.base.ctx.PrbAction (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings._extractSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings.updateSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings — INHERITS → gui.prb_control.items.unit_items.DynamicRosterSettings (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler._Comp7LightScheduler__checkLeave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler._Comp7LightScheduler__doLeave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler._Comp7LightScheduler__update (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler.prbDispatcher (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsHandler — INHERITS → gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator._createPlayerValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._Comp7LightSquadEntity__onPreviewVehicleSelected (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._Comp7LightSquadEntity__onVehicleClientStateChanged (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._buildStats (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createActionsHandler (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createActionsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createRosterSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createScheduler (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.getQueueType (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.leave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._showUnitActionNames (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint._doCreate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint.configure (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._Comp7LightVehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._getValidLevels (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher.start (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher.stop (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isHangarViewLoaded (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isViewShown (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__onViewLoaded (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__showView (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__subscribe (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__unsubscribe (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__app (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.DynamicRosterSettings — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.DynamicRosterSettings._extractSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.DynamicRosterSettings — INHERITS → gui.prb_control.items.unit_items.UnitRosterSettings (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.update (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.items (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.waitForSync (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getID (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx — DECLARES_METHOD → comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.prequeue_storage_getter — INHERITS → gui.prb_control.storages.storage_getter (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- comp7_light.gui.prb_control.entities.squad.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.squad.entity — IMPORTS → json (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:25Z | runtime_introspection | Read-only REPL inventory: 129 symbols and 133 relationships.
