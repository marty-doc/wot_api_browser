# gui.impl.lobby.crew.container_vews.common.base_personal_case_controller runtime API

- Module: gui.impl.lobby.crew.container_vews.common.base_personal_case_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:30Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BasePersonalCaseComponentViewEvents", 
    "BasePersonalCaseController", 
    "Event", 
    "InteractionController", 
    "event_dispatcher", 
    "showRetrainSingleDialog", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseComponentViewEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.container_views.base.events.ComponentEventsBase"
  ]
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getEvents", 
    "_getEventsProvider", 
    "_onChangeVehicleClick", 
    "_onRetrainClick"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.controllers.InteractionController"
  ]
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._getEventsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._onChangeVehicleClick

- Kind: method
- Signature: (self, tankmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._onRetrainClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.Event"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_getEvents", 
    "_getEventsProvider", 
    "context", 
    "eventsProvider", 
    "itemsCache", 
    "refresh", 
    "subscribe", 
    "unsubscribe", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController._getEventsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.eventsProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.view

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.showRetrainSingleDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseComponentViewEvents — INHERITS → gui.impl.lobby.container_views.base.events.ComponentEventsBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._onChangeVehicleClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._onRetrainClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController — INHERITS → gui.impl.lobby.container_views.base.controllers.InteractionController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.Event — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.Event.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.refresh (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.context (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.eventsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.view (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:55:32Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 19 relationships.
