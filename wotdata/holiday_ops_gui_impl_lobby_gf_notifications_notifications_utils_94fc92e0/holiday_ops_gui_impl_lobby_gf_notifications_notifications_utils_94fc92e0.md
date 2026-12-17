# holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils runtime API

- Module: holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:54:58Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "FUNCTIONAL_FLAG", 
    "HangarState", 
    "HolidayOpsState", 
    "absolute_import", 
    "createNavigationAction", 
    "createStylePreviewAction", 
    "getLobbyStateMachine", 
    "getVehicleCDForPreview", 
    "hideVehiclePreview", 
    "isAcceptableState", 
    "showHangar", 
    "showStylePreview", 
    "switchHolidayOpsView"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.FUNCTIONAL_FLAG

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

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/base/proto_states.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_HolidayOpsState__DEFAULT_CAMERAS", 
    "_HolidayOpsState__friendsService", 
    "_HolidayOpsState__handleSelectedEntityUpdated", 
    "_HolidayOpsState__hangarSpace", 
    "_HolidayOpsState__hoController", 
    "_HolidayOpsState__restoreObjectCamera", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getView", 
    "_onEntered", 
    "_onExited", 
    "_switchCameraToTank", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin", 
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._HolidayOpsState__restoreObjectCamera

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._switchCameraToTank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.createNavigationAction

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "objectName", 
      "executeBeforeSwitch"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/notifications_utils.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.createStylePreviewAction

- Kind: function
- Signature: (style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "style"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/notifications_utils.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.getVehicleCDForPreview

- Kind: function
- Signature: (style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "style"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/preview.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.hideVehiclePreview

- Kind: function
- Signature: (back=True, close=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "back", 
      "close"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.isAcceptableState

- Kind: function
- Signature: (prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/notifications_utils.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.showStylePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehCD", 
      "style", 
      "descr", 
      "backCallback"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1547, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.switchHolidayOpsView

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "objectName", 
      "executeBeforeSwitch"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_navigation_helper.py", 
    "first_line": 13, 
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

- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState — INHERITS → gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._HolidayOpsState__restoreObjectCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._switchCameraToTank (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState — INHERITS → holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:54:58Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 14 relationships.
