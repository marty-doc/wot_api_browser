# fun_random.gui.prb_control.entities.squad.entity runtime API

- Module: fun_random.gui.prb_control.entities.squad.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:09Z
- Symbols: 505
- Resources: 0

## Runtime symbols

### fun_random.gui.prb_control.entities.squad.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "BalancedSquadActionsHandler", 
    "BalancedSquadDynamicRosterSettings", 
    "CLIENT_UNIT_CMD", 
    "FUNCTIONAL_FLAG", 
    "FUN_EVENT_ID_KEY", 
    "FunRandomActionsValidator", 
    "FunRandomSquadEntity", 
    "FunRandomSquadEntryPoint", 
    "FunRandomSquadScheduler", 
    "FunRandomVehiclesWatcher", 
    "FunSquadChangeSubModeCtx", 
    "FunSquadSettingsCtx", 
    "IEventsCache", 
    "IFunRandomController", 
    "ILobbyContext", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "REQUEST_TYPE", 
    "SelectResult", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "SquadRestrictionsMixin", 
    "UNIT_ERROR", 
    "UNKNOWN_EVENT_ID", 
    "Vehicle", 
    "_logger", 
    "absolute_import", 
    "account_helpers", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_eventDispatcher", 
    "g_prbCtrlEvents", 
    "logging", 
    "notifyCaller", 
    "typing"
  ]
}

### fun_random.gui.prb_control.entities.squad.entity.BalancedSquadActionsHandler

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

### fun_random.gui.prb_control.entities.squad.entity.BalancedSquadActionsHandler._isSquadHavePlayersInBattle

- Kind: method
- Signature: (slotPlayer, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.BalancedSquadActionsHandler", 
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

### fun_random.gui.prb_control.entities.squad.entity.BalancedSquadActionsHandler._validateUnitState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.BalancedSquadActionsHandler", 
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

### fun_random.gui.prb_control.entities.squad.entity.BalancedSquadDynamicRosterSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_extractSettings", 
    "_getVehicleLevels"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.DynamicRosterSettings"
  ]
}

### fun_random.gui.prb_control.entities.squad.entity.BalancedSquadDynamicRosterSettings._extractSettings

- Kind: method
- Signature: (self, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.BalancedSquadDynamicRosterSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unit"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.BalancedSquadDynamicRosterSettings._getVehicleLevels

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.BalancedSquadDynamicRosterSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/entity.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.CLIENT_UNIT_CMD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CHANGE_FUN_EVENT_ID", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG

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

### fun_random.gui.prb_control.entities.squad.entity.FUN_EVENT_ID_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomActionsValidator._createSlotsValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomActionsValidator._createStateValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomActionsValidator._createVehiclesValidator

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomActionsValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/actions_validator.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_FunRandomSquadEntity__doSubModeSelectAction", 
    "_FunRandomSquadEntity__eventsCache", 
    "_FunRandomSquadEntity__funRandomController", 
    "_FunRandomSquadEntity__getUnitSubModeID", 
    "_FunRandomSquadEntity__lobbyContext", 
    "_FunRandomSquadEntity__notifySubModeSwitching", 
    "_FunRandomSquadEntity__onInventoryVehiclesUpdated", 
    "_FunRandomSquadEntity__onServerSettingChanged", 
    "_FunRandomSquadEntity__onUnitMemberVehiclesChanged", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createRosterSettings", 
    "_createScheduler", 
    "_getRequestHandlers", 
    "_vehicleStateCondition", 
    "changeFunSubMode", 
    "doSelectAction", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "getSquadLevelBounds", 
    "init", 
    "isBalancedSquadEnabled", 
    "leave", 
    "setReserve", 
    "squadRestrictions", 
    "unit_onUnitExtraChanged", 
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

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._FunRandomSquadEntity__doSubModeSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._FunRandomSquadEntity__getUnitSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._FunRandomSquadEntity__notifySubModeSwitching

- Kind: method
- Signature: (self, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._FunRandomSquadEntity__onInventoryVehiclesUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._FunRandomSquadEntity__onServerSettingChanged

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._FunRandomSquadEntity__onUnitMemberVehiclesChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._createRosterSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._getRequestHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._vehicleStateCondition

- Kind: method
- Signature: (self, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "v"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.changeFunSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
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
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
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
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.getSquadLevelBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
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
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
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
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.setReserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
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
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.squadRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity"
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.unit_onUnitExtraChanged

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extras"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.unit_onUnitPlayerRemoved

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "playerData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playerID", 
      "prevRoleFlags", 
      "nextRoleFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.unit_onUnitVehicleChanged

- Kind: method
- Signature: (self, dbID, vehInvID, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehInvID", 
      "vehTypeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.unit_onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_FunRandomSquadEntryPoint__abortSelection", 
    "_FunRandomSquadEntryPoint__funRandomController", 
    "_doCreate", 
    "makeDefCtx", 
    "select", 
    "setExtData"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint._FunRandomSquadEntryPoint__abortSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint._doCreate

- Kind: method
- Signature: (self, unitMgr, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint", 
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
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint.setExtData

- Kind: method
- Signature: (self, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/entity.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_FUN_RES_ROOT", 
    "_FunRandomSquadScheduler__checkLeave", 
    "_FunRandomSquadScheduler__platoonCtrl", 
    "_checkControllerLeave", 
    "_doLeave", 
    "_startListening", 
    "_stopListening", 
    "notifySubModeSwitching"
  ], 
  "bases": [
    "fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler"
  ]
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler._FunRandomSquadScheduler__checkLeave

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/scheduler.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler._checkControllerLeave

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/scheduler.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler._doLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/scheduler.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler._startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/scheduler.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler._stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/scheduler.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler.notifySubModeSwitching

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subModesWatcher", 
      "subModeID"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_FunRandomVehiclesWatcher__itemsCache", 
    "_getAllowedVehicleTypes", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher._getAllowedVehicleTypes

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher._getForbiddenVehicleClasses

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher._getForbiddenVehicleTypes

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher", 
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
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/pre_queue/vehicles_watcher.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher._getValidLevels

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/pre_queue/vehicles_watcher.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/prb_control/entities/pre_queue/vehicles_watcher.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.FunSquadChangeSubModeCtx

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

### fun_random.gui.prb_control.entities.squad.entity.FunSquadChangeSubModeCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunSquadChangeSubModeCtx", 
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

### fun_random.gui.prb_control.entities.squad.entity.FunSquadChangeSubModeCtx.getDesiredSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunSquadChangeSubModeCtx", 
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

### fun_random.gui.prb_control.entities.squad.entity.FunSquadChangeSubModeCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunSquadChangeSubModeCtx", 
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

### fun_random.gui.prb_control.entities.squad.entity.FunSquadSettingsCtx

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

### fun_random.gui.prb_control.entities.squad.entity.FunSquadSettingsCtx.getDesiredSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.FunSquadSettingsCtx", 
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

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache"
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache"
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache"
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache"
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IEventsCache"
}

### fun_random.gui.prb_control.entities.squad.entity.IFunRandomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IFunRandomController"
}

### fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IFunRandomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IFunRandomController"
}

### fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IFunRandomController"
}

### fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IFunRandomController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "desiredSubModeID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IFunRandomController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "trustedSource"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IFunRandomController"
}

### fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IFunRandomController"
}

### fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.IFunRandomController"
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext"
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE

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

### fun_random.gui.prb_control.entities.squad.entity.QUEUE_TYPE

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

### fun_random.gui.prb_control.entities.squad.entity.REQUEST_TYPE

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

### fun_random.gui.prb_control.entities.squad.entity.SelectResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SelectResult(isProcessed, newEntry)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### fun_random.gui.prb_control.entities.squad.entity.SelectResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SelectResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.SelectResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SelectResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SelectResult", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.SelectResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SelectResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SelectResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### fun_random.gui.prb_control.entities.squad.entity.SelectResult.isProcessed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SelectResult"
}

### fun_random.gui.prb_control.entities.squad.entity.SelectResult.newEntry

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SelectResult"
}

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity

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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Kind: method
- Signature: (self, resourceStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity"
}

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState

- Kind: method
- Signature: (self, vehicle, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition

- Kind: method
- Signature: (self, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntity", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntryPoint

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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntryPoint", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadEntryPoint", 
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

### fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createSquadRestrictionsProvider", 
    "finiRestrictedRoleDataProvider", 
    "hasSlotForVehicle", 
    "initRestrictedRoleDataProvider", 
    "isSquadRestrictionValid", 
    "isVehicleSuitableForSquad", 
    "squadRestrictions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin._createSquadRestrictionsProvider

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/mixins.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.finiRestrictedRoleDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/mixins.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.hasSlotForVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/mixins.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.initRestrictedRoleDataProvider

- Kind: method
- Signature: (self, unit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unit"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/mixins.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.isSquadRestrictionValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/mixins.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.isVehicleSuitableForSquad

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/mixins.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.squadRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin"
}

### fun_random.gui.prb_control.entities.squad.entity.UNIT_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 114, 
  "attribute_names": [
    "ACCOUNT_BANNED", 
    "ACCOUNT_RESTORED", 
    "ADD_MEMBER_FAIL", 
    "ADD_PLAYER_FAIL", 
    "ALREADY_INVITED", 
    "ALREADY_IN_SLOT", 
    "ALREADY_JOINED_UNIT", 
    "ASSIGN_MEMBER_FAIL", 
    "ASYNC_CALL_FAILED", 
    "BAD_ACCOUNT_TYPE", 
    "BAD_ARENA_BONUS_TYPE", 
    "BAD_CLAN", 
    "BAD_DIVISION", 
    "BAD_FALLOUT_TYPE", 
    "BAD_JOINING_ACC", 
    "BAD_PARAMS", 
    "BAD_POINTS_SUM", 
    "BAD_ROSTER_PACK", 
    "BAD_SLOT_IDX", 
    "BAD_VEHICLES_SET", 
    "BAD_VEHICLE_LEVEL", 
    "BAD_VEHICLE_TYPE", 
    "BAD_WGSH_CMD", 
    "CANNOT_LEAD", 
    "CANT_CHANGE_DIVISION", 
    "CANT_FIND_UNIT_MGR", 
    "CANT_INVITE", 
    "CANT_PICK_LEADER", 
    "CLAN_CHANGED", 
    "COMP7_QUALIFICATION", 
    "COOLDOWN", 
    "EXPIRED_PLAY_LIMITS", 
    "EXPIRED_PLAY_LIMITS_TO_COMMANDER", 
    "EXTERNAL_UNIT_NOT_ENABLED", 
    "FAIL_EXT_ACCOUNT_CALL", 
    "FAIL_EXT_BATTLE_MGR_CALL", 
    "FAIL_EXT_UNIT_MGR_CALL", 
    "FAIL_EXT_UNIT_QUEUE_CALL", 
    "FAIL_EXT_UNIT_QUEUE_START", 
    "FAIL_UNIT_METHOD", 
    "FORT_BATTLE_END", 
    "GET_READY_VEHICLE_FAIL", 
    "GET_VEHICLE_FAIL", 
    "HAS_IN_ARENA_MEMBERS", 
    "INSUFFICIENT_ROLE", 
    "INVALID_ACCOUNT", 
    "INVITE_REMOVED", 
    "JOIN_CTX_LOCK", 
    "KICKED_CANDIDATE", 
    "KICKED_PLAYER", 
    "KICKED_PLAYER_TO_JOIN_ASSEMBLED_UNIT", 
    "KICKED_SEARCH_ONLY_PLAYER", 
    "LEGIONARIES_FORBIDDEN", 
    "MODE_OFFLINE", 
    "NOT_IDLE", 
    "NOT_INVITED", 
    "NOT_IN_QUEUE", 
    "NOT_IN_SEARCH", 
    "NOT_READY", 
    "NO_ACCOUNT", 
    "NO_ARENA_VEHICLES", 
    "NO_AVAILABLE_SLOTS", 
    "NO_CLAN_MEMBERS", 
    "NO_PLAYER", 
    "NO_UNIT", 
    "NO_UNIT_ASSEMBLER", 
    "NO_UNIT_MGR", 
    "NO_VEHICLES", 
    "OFFLINE_PLAYER", 
    "OFF_SEASON", 
    "OK", 
    "PLAYER_IGNORED", 
    "PLAYER_READY", 
    "PREV_RATED_BATTLE_IN_PROGRESS", 
    "REMOVED_PLAYER", 
    "REMOVE_PLAYER_FAIL", 
    "RESTRICT_INVITED", 
    "RESTRICT_LEGIONARIES", 
    "SET_MEMBER_READY_FAIL", 
    "SLOT_NOT_CLOSED", 
    "SLOT_OCCUPIED", 
    "SLOT_RESERVED", 
    "SORTIES_FORBIDDEN", 
    "SPEC_BATTLE_END", 
    "TIMEOUT", 
    "TOO_FEW_POINTS", 
    "TOO_FEW_VEHICLES", 
    "TOO_FEW_VEHICLE_TYPE", 
    "TOO_MANY_CLOSED_SLOTS", 
    "TOO_MANY_LEGIONARIES", 
    "TOO_MANY_ROSTERS", 
    "TOO_MANY_VEHICLES", 
    "TOO_MANY_VEHICLE_TYPE", 
    "UNIT_ADD_FAIL", 
    "UNIT_ASSEMBLER_DISABLED", 
    "UNIT_ASSEMBLER_NO_DATE_RECEIVED", 
    "UNIT_ASSEMBLER_NO_MATCH_POSSIBLE", 
    "UNIT_ASSEMBLER_TIMEOUT", 
    "UNIT_ASSEMBLER_UNIT_NOT_SUPPORTED", 
    "UNIT_BACK_TO_QUEUE", 
    "UNIT_CHANGED_LEADER", 
    "UNIT_DESTROYED", 
    "UNIT_KICKED_FROM_QUEUE", 
    "UNIT_LOCKED_IN_QUEUE", 
    "UNIT_MGR_ENTITY_CREATION_FAIL", 
    "UNIT_NOT_IN_QUEUE", 
    "UNIT_RESTORED", 
    "VEHICLE_MISMATCH", 
    "VEHICLE_NOT_CHOSEN", 
    "WAITING_FOR_JOIN", 
    "WRONG_UNITMGR", 
    "WRONG_UNIT_API", 
    "WRONG_UNIT_REQUISITES", 
    "WRONG_VEHICLE"
  ], 
  "bases": []
}

### fun_random.gui.prb_control.entities.squad.entity.UNKNOWN_EVENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.squad.entity.Vehicle"
}

### fun_random.gui.prb_control.entities.squad.entity._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### fun_random.gui.prb_control.entities.squad.entity.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### fun_random.gui.prb_control.entities.squad.entity.g_eventDispatcher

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

### fun_random.gui.prb_control.entities.squad.entity.notifyCaller

- Kind: function
- Signature: (callback, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "callback", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_helpers.py", 
    "first_line": 82, 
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

- fun_random.gui.prb_control.entities.squad.entity.BalancedSquadActionsHandler — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.BalancedSquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.BalancedSquadActionsHandler — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.BalancedSquadActionsHandler._validateUnitState (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.BalancedSquadActionsHandler — INHERITS → gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.BalancedSquadDynamicRosterSettings — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.BalancedSquadDynamicRosterSettings._extractSettings (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.BalancedSquadDynamicRosterSettings — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.BalancedSquadDynamicRosterSettings._getVehicleLevels (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.BalancedSquadDynamicRosterSettings — INHERITS → gui.prb_control.items.unit_items.DynamicRosterSettings (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.CLIENT_UNIT_CMD — INHERITS → UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.CLIENT_UNIT_CMD — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomActionsValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomActionsValidator._createSlotsValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomActionsValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomActionsValidator._createStateValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomActionsValidator — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomActionsValidator._createVehiclesValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomActionsValidator — INHERITS → gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._FunRandomSquadEntity__doSubModeSelectAction (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._FunRandomSquadEntity__getUnitSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._FunRandomSquadEntity__notifySubModeSwitching (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._FunRandomSquadEntity__onInventoryVehiclesUpdated (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._FunRandomSquadEntity__onServerSettingChanged (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._FunRandomSquadEntity__onUnitMemberVehiclesChanged (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._createActionsHandler (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._createActionsValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._createRosterSettings (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._createScheduler (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._getRequestHandlers (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity._vehicleStateCondition (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.changeFunSubMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.doSelectAction (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.fini (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.getQueueType (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.getSquadLevelBounds (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.init (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.leave (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.setReserve (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity.squadRestrictions (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntity — INHERITS → gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint._FunRandomSquadEntryPoint__abortSelection (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint._doCreate (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint.select (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint.setExtData (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadEntryPoint — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler._FunRandomSquadScheduler__checkLeave (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler._checkControllerLeave (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler._doLeave (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler._startListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler._stopListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler.notifySubModeSwitching (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomSquadScheduler — INHERITS → fun_random.gui.prb_control.entities.pre_queue.scheduler.FunRandomScheduler (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher._getValidLevels (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher.start (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher.stop (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.FunRandomVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.FunSquadChangeSubModeCtx — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunSquadChangeSubModeCtx.getCooldown (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunSquadChangeSubModeCtx — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunSquadChangeSubModeCtx.getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunSquadChangeSubModeCtx — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunSquadChangeSubModeCtx.getRequestType (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunSquadChangeSubModeCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.FunSquadSettingsCtx — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.FunSquadSettingsCtx.getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.FunSquadSettingsCtx — INHERITS → gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.clear (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.fini (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getActionEntities (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getActions (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getActiveQuests (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getAffectedAction (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getAllEvents (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getAllQuests (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getBattleQuests (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getBoosterAction (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getCompensation (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getCurrentEvents (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getDailyQuests (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getEconomicsAction (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getEvents (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getFutureEvents (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getGroups (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getHiddenQuests (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getItemAction (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getMotiveQuests (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getPersonalMissions (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getPremiumQuests (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getProgressiveReward (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getQuestByID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getQuests (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getRankedQuests (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getRentAction (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.init (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.start (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.stop (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.update (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.dailyQuests (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.isStarted (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.prefetcher (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.questsProgress (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.IEventsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.IFunRandomController — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IFunRandomController — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IFunRandomController — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IFunRandomController — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IFunRandomController — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IFunRandomController — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IFunRandomController — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.clear (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getBattlesCount (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getCredentials (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getGuiCtx (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getPeripheryName (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getRegionCode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.getServerSettings (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.isAccountComplete (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.setAccountComplete (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.setCredentials (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.setServerSettings (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.update (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.collectUiStats (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.REQUEST_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.REQUEST_TYPE — INHERITS → gui.prb_control.settings.REQUEST_TYPE (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.SelectResult — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SelectResult._asdict (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SelectResult — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SelectResult._make (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SelectResult — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SelectResult._replace (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SelectResult — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.SelectResult.isProcessed (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.SelectResult — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.SelectResult.newEntry (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.SelectResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity.fini (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity.init (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntryPoint — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntryPoint — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadEntryPoint — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin._createSquadRestrictionsProvider (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.finiRestrictedRoleDataProvider (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.hasSlotForVehicle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.initRestrictedRoleDataProvider (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.isSquadRestrictionValid (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.isVehicleSuitableForSquad (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.squadRestrictions (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__createModules (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._buildCrew (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._calcSellPrice (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._compare (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._getDescriptor (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._getShortInfo (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._mayPurchase (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._parseCompDescr (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._parserOptDevs (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle._sortByType (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.calcCrewBonuses (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.checkUndamagedState (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.clearCustomState (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.clearPostProgression (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.copyCrew (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.createAppliedOutfits (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getAnchors (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getBonusCamo (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getCrewWithSkills (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getCustomState (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getDisclaimerTag (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getExtraIconInfo (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getGUIEmblemID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getMechanics (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getNewC11nItems (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getOutfit (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getOutfitComponent (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getPerfectCrew (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getRentPackage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getShopIcon (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getSimilarCrew (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getState (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getUnlocksDescr (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasBonusCamo (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasDisclaimer (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasLimitedRestore (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasLockMode (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasOutfit (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasStyle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.initCrew (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.installPostProgression (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.installPostProgressionItem (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoEquipFull (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoLoadFull (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isCustomStateSet (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isGroupReady (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isPreviewAllowed (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRecentlyRestored (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRestoreAvailable (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRestorePossible (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRoleSlotExists (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRotationApplied (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.mayPurchase (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.mayRent (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.mayRestore (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.postProgressionAvailability (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.setCustomOutfit (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.setCustomState (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_METHOD → fun_random.gui.prb_control.entities.squad.entity.Vehicle.setOutfits (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.activeInNationGroup (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.ammoMaxSize (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.ammoMinSize (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.battleAbilities (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.battleBoosters (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.bonuses (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.buyPrices (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.canNotBeSold (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.canSell (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.canTradeIn (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.canTradeOff (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.chassis (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.clanLock (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.compactDescr (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.consumables (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.crew (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.crewIndices (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.currentSeasonRent (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.dailyXPFactor (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.discountPercentage (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.engine (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.fuelTank (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.fullDescription (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.groupIDs (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.gun (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasBattleTurrets (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasConsumables (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasCrew (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasModulesToSelect (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasNationGroup (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasOptionalDevices (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasRentPackages (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasShells (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.hasTurrets (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.health (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.icon (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.iconContour (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.iconSmall (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.iconUnique (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.iconUniqueLight (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.invID (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAlive (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAmmoEmpty (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAmmoFull (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoEquip (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoLoad (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoRentStyle (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoRepair (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAutoReturn (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isAwaitingBattle (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isBroken (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isCollectible (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isCrewFull (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isCrewHidden (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isCrewLocked (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isDisabled (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isDisabledForBuy (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isEarnCrystals (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isElite (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isEquipmentLocked (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isEvent (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isExternalRent (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isFavorite (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isFreeExchange (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isFreeXpReserve (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isFullyElite (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isInBattle (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isInPrebattle (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isInUnit (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isLocked (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isModeHidden (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isObserver (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isOutfitLocked (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isPostProgressionActive (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isPostProgressionExists (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isPremium (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isPremiumIGR (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isPurchased (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isReadyToFight (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRentAvailable (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRentPromotion (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRentable (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRented (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRoleSlotActive (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isScout (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isSeasonRent (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isSecret (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isSelected (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isSpecial (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isStorageHidden (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isTelecom (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isTelecomDealOver (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isTelecomRent (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isTradeInAvailable (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isUnique (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isUnrecoverable (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isWheeledTech (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isWotPlus (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.isXPToTman (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.lastCrew (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.level (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.lock (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.longUserName (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.maxRentDuration (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.minRentDuration (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.minRentPrice (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.miscAttrs (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.modelState (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.modules (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.name (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.optDevices (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.outfits (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.postProgression (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.radio (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentCompensation (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentExpiryState (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentExpiryTime (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentLeftBattles (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentLeftTime (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentLeftWins (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentPackages (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentalIsActive (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.rentalIsOver (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.repairCost (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.restorePrice (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.role (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.roleActions (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.roleActionsLabels (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.roleLabel (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.rotationGroupIdx (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.rotationGroupNum (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.searchableShortUserName (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.searchableUserName (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.settings (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.setupLayouts (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.shells (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.shortUserName (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.tags (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.tradeOffPrice (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.turret (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.type (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.typeBigIconResource (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.typeDescr (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.typeOfLockingArena (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.typeUserName (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.unlockedBy (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.userName (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — DECLARES_PROPERTY → fun_random.gui.prb_control.entities.squad.entity.Vehicle.xp (Runtime property descriptor)
- fun_random.gui.prb_control.entities.squad.entity.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.entity — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- fun_random.gui.prb_control.entities.squad.entity — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- fun_random.gui.prb_control.entities.squad.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- fun_random.gui.prb_control.entities.squad.entity — IMPORTS → account_helpers (Runtime module namespace reference)
- fun_random.gui.prb_control.entities.squad.entity — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.prb_control.entities.squad.entity — IMPORTS → logging (Runtime module namespace reference)
- fun_random.gui.prb_control.entities.squad.entity — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:09Z | runtime_introspection | Read-only REPL inventory: 505 symbols and 509 relationships.
