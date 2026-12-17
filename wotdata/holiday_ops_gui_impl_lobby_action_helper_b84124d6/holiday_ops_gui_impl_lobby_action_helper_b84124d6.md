# holiday_ops.gui.impl.lobby.action_helper runtime API

- Module: holiday_ops.gui.impl.lobby.action_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:54:34Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.action_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTION_TO_STATES", 
    "BONUS_NAME_TO_BUTTON_ACTION", 
    "ButtonActionType", 
    "GiftMachineState", 
    "GladeTownState", 
    "HOATMReward", 
    "MarketplaceState", 
    "RewardsState", 
    "SackOwnerState", 
    "_FIRST_LVL", 
    "absolute_import", 
    "getAdvancedBonusName", 
    "getBonusesNames", 
    "getButtonAction", 
    "typing", 
    "viewitems"
  ]
}

### holiday_ops.gui.impl.lobby.action_helper.ButtonActionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "TOEVENT", 
    "TOGIFTMACHINE", 
    "TOMARKERTPLACE", 
    "TOREWARDS", 
    "TOSACKOWNER", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.action_helper.GiftMachineState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "_GiftMachineState__giftMachineCtrl", 
    "_GiftMachineState__objectName", 
    "_GiftMachineState__update", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "getObject", 
    "registerTransitions"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

### holiday_ops.gui.impl.lobby.action_helper.GiftMachineState._GiftMachineState__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.action_helper.GiftMachineState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.action_helper.GiftMachineState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.action_helper.GiftMachineState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.action_helper.GiftMachineState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.action_helper.GiftMachineState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.action_helper.GiftMachineState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.action_helper.GiftMachineState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.action_helper.GiftMachineState.getObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.action_helper.GiftMachineState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.action_helper.GiftMachineState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.action_helper.GiftMachineState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.action_helper.GladeTownState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.GladeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.action_helper.HOATMReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MARKETPLACE", 
    "MARKETPLACE_TOKEN", 
    "SACK_OWNER", 
    "SACK_OWNER_TOKEN", 
    "ShortName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.action_helper.MarketplaceState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_MarketplaceState__hoController", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "getObject", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### holiday_ops.gui.impl.lobby.action_helper.MarketplaceState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.action_helper.MarketplaceState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.action_helper.MarketplaceState.getObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.action_helper.MarketplaceState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.action_helper.MarketplaceState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.action_helper.MarketplaceState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.action_helper.MarketplaceState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.action_helper.MarketplaceState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.action_helper.RewardsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

### holiday_ops.gui.impl.lobby.action_helper.SackOwnerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getBackNavigationDescription"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin", 
    "holiday_ops.gui.impl.lobby.states.ChallengeTabState"
  ]
}

### holiday_ops.gui.impl.lobby.action_helper.SackOwnerState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.action_helper.SackOwnerState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.action_helper._FIRST_LVL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops.gui.impl.lobby.action_helper.getAdvancedBonusName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "addGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/holiday_ops_helper.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.action_helper.getBonusesNames

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/action_helper.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.action_helper.getButtonAction

- Kind: function
- Signature: (level, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "level", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/action_helper.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.action_helper.viewitems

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
    "first_line": 272, 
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

- holiday_ops.gui.impl.lobby.action_helper.ButtonActionType — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.action_helper.GiftMachineState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.action_helper.GiftMachineState._GiftMachineState__update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.action_helper.GiftMachineState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.action_helper.GiftMachineState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.action_helper.GiftMachineState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.action_helper.GiftMachineState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.action_helper.GiftMachineState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.action_helper.GiftMachineState.getNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.action_helper.GiftMachineState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.action_helper.GiftMachineState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.action_helper.GiftMachineState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.action_helper.GiftMachineState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.action_helper.GiftMachineState — INHERITS → holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.action_helper.GladeTownState — INHERITS → holiday_ops.gui.impl.lobby.states.GladeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.action_helper.HOATMReward — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.action_helper.MarketplaceState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.action_helper.MarketplaceState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.action_helper.MarketplaceState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.action_helper.MarketplaceState.getObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.action_helper.MarketplaceState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.action_helper.MarketplaceState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.action_helper.MarketplaceState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.action_helper.MarketplaceState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.action_helper.MarketplaceState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.action_helper.RewardsState — INHERITS → holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.action_helper.SackOwnerState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.action_helper.SackOwnerState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.action_helper.SackOwnerState — INHERITS → holiday_ops.gui.impl.lobby.states.ChallengeTabState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.action_helper.SackOwnerState — INHERITS → holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.action_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:54:34Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 20 relationships.
