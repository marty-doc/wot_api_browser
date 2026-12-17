# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:07Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "EVENTBOARDS_ALIASES", 
    "EVENT_BUS_SCOPE", 
    "EventBoardsDetailsAwardsView", 
    "EventBoardsDetailsBattleView", 
    "EventBoardsDetailsBrowserView", 
    "EventBoardsDetailsContainerView", 
    "EventBoardsDetailsContainerViewMeta", 
    "EventBoardsDetailsVehiclesView", 
    "IEventBoardController", 
    "absolute_import", 
    "dependency", 
    "events", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EVENTBOARDS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AWARD_STRIPE_RENDERER", 
    "BASE_PLAYER_AWARD_RENDERER", 
    "BASE_PLAYER_BATTLE_RENDERER", 
    "EVENTBOARDS_AWARD_RENDERER_ALIAS", 
    "EVENTBOARDS_DETAILS_AWARDS_ALIAS", 
    "EVENTBOARDS_DETAILS_AWARDS_LINKAGE", 
    "EVENTBOARDS_DETAILS_AWARDS_VIEW", 
    "EVENTBOARDS_DETAILS_BATTLE_ALIAS", 
    "EVENTBOARDS_DETAILS_BATTLE_LINKAGE", 
    "EVENTBOARDS_DETAILS_BATTLE_VIEW", 
    "EVENTBOARDS_DETAILS_BROWSER_ALIAS", 
    "EVENTBOARDS_DETAILS_BROWSER_LINKAGE", 
    "EVENTBOARDS_DETAILS_BROWSER_VIEW", 
    "EVENTBOARDS_DETAILS_CONTAINER_VIEW", 
    "EVENTBOARDS_DETAILS_VEHICLES_ALIAS", 
    "EVENTBOARDS_DETAILS_VEHICLES_LINKAGE", 
    "EVENTBOARDS_DETAILS_VEHICLES_VIEW", 
    "RESULT_FILTER_POPOVER_ALIAS", 
    "RESULT_FILTER_POPOVER_VEHICLES_ALIAS", 
    "TOP_PLAYER_AWARD_RENDERER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsAwardsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_extra", 
    "_linkage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsBattleView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_extra", 
    "_linkage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsBrowserView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_linkage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventBoardsDetailsContainerView__handleDetailsClose", 
    "_dispose", 
    "_extra", 
    "_linkage", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "closeView", 
    "eventsController"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.EventBoardsDetailsContainerViewMeta.EventBoardsDetailsContainerViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView._EventBoardsDetailsContainerView__handleDetailsClose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_details_container_view.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_details_container_view.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_details_container_view.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_details_container_view.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_details_container_view.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setInitDataS", 
    "closeView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerViewMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsDetailsContainerViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerViewMeta.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EventBoardsDetailsContainerViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsVehiclesView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_linkage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "cleanEventsData", 
    "getEvents", 
    "getEventsSettingsData", 
    "getHangarFlag", 
    "getHangarFlagData", 
    "getLeaderboard", 
    "getMyEventsTopData", 
    "getMyLeaderboardInfo", 
    "getPlayerEventsData", 
    "getPlayerProgression", 
    "hasEvents", 
    "isElenQuestsStatusWrong", 
    "joinEvent", 
    "leaveEvent", 
    "updateHangarFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.cleanEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getEvents

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getEventsSettingsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getHangarFlag

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getHangarFlagData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getLeaderboard

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getMyEventsTopData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getMyLeaderboardInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getPlayerEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getPlayerProgression

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.hasEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.isElenQuestsStatusWrong

- Kind: method
- Signature: (self, currentEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.joinEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.leaveEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.updateHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 47, 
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

- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EVENTBOARDS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsAwardsView — INHERITS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsBattleView — INHERITS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsBrowserView — INHERITS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerViewMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerViewMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView._EventBoardsDetailsContainerView__handleDetailsClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView — INHERITS → gui.Scaleform.daapi.view.meta.EventBoardsDetailsContainerViewMeta.EventBoardsDetailsContainerViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsVehiclesView — INHERITS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.EventBoardsDetailsContainerView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.cleanEventsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getEventsSettingsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getHangarFlagData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getLeaderboard (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getMyEventsTopData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getMyLeaderboardInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getPlayerEventsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.getPlayerProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.hasEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.isElenQuestsStatusWrong (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.joinEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.leaveEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController.updateHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view.IEventBoardController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:07Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 34 relationships.
