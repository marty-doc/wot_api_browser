# gui.impl.lobby.container_views.base.controllers runtime API

- Module: gui.impl.lobby.container_views.base.controllers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:31Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.impl.lobby.container_views.base.controllers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ComponentEventsBase", 
    "Event", 
    "IItemsCache", 
    "InteractionController", 
    "dependency", 
    "typing"
  ]
}

### gui.impl.lobby.container_views.base.controllers.ComponentEventsBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "debugEvents", 
    "events"
  ], 
  "bases": [
    "events_container.EventsContainer"
  ]
}

### gui.impl.lobby.container_views.base.controllers.ComponentEventsBase.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.ComponentEventsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/events.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.container_views.base.controllers.ComponentEventsBase.events

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.ComponentEventsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/events.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.container_views.base.controllers.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.impl.lobby.container_views.base.controllers.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.container_views.base.controllers.IItemsCache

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

### gui.impl.lobby.container_views.base.controllers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.controllers.IItemsCache"
}

### gui.impl.lobby.container_views.base.controllers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.IItemsCache", 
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

### gui.impl.lobby.container_views.base.controllers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.IItemsCache", 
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

### gui.impl.lobby.container_views.base.controllers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.controllers.IItemsCache"
}

### gui.impl.lobby.container_views.base.controllers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.IItemsCache", 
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

### gui.impl.lobby.container_views.base.controllers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.IItemsCache", 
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

### gui.impl.lobby.container_views.base.controllers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.controllers.IItemsCache"
}

### gui.impl.lobby.container_views.base.controllers.InteractionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.impl.lobby.container_views.base.controllers.InteractionController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/controllers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.container_views.base.controllers.InteractionController._getEventsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/controllers.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.container_views.base.controllers.InteractionController.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController"
}

### gui.impl.lobby.container_views.base.controllers.InteractionController.eventsProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController"
}

### gui.impl.lobby.container_views.base.controllers.InteractionController.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/controllers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.container_views.base.controllers.InteractionController.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/controllers.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.container_views.base.controllers.InteractionController.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/controllers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.container_views.base.controllers.InteractionController.view

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.container_views.base.controllers.ComponentEventsBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.controllers.ComponentEventsBase.debugEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.ComponentEventsBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.controllers.ComponentEventsBase.events (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.ComponentEventsBase — INHERITS → events_container.EventsContainer (Runtime class __bases__)
- gui.impl.lobby.container_views.base.controllers.Event — DECLARES_METHOD → gui.impl.lobby.container_views.base.controllers.Event.clear (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.container_views.base.controllers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.container_views.base.controllers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.container_views.base.controllers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.container_views.base.controllers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.container_views.base.controllers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.controllers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.container_views.base.controllers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.controllers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.container_views.base.controllers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.controllers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.container_views.base.controllers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.container_views.base.controllers.InteractionController — DECLARES_METHOD → gui.impl.lobby.container_views.base.controllers.InteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.InteractionController — DECLARES_METHOD → gui.impl.lobby.container_views.base.controllers.InteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.InteractionController — DECLARES_METHOD → gui.impl.lobby.container_views.base.controllers.InteractionController.refresh (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.InteractionController — DECLARES_METHOD → gui.impl.lobby.container_views.base.controllers.InteractionController.subscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.InteractionController — DECLARES_METHOD → gui.impl.lobby.container_views.base.controllers.InteractionController.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.InteractionController — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.controllers.InteractionController.context (Runtime property descriptor)
- gui.impl.lobby.container_views.base.controllers.InteractionController — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.controllers.InteractionController.eventsProvider (Runtime property descriptor)
- gui.impl.lobby.container_views.base.controllers.InteractionController — DECLARES_PROPERTY → gui.impl.lobby.container_views.base.controllers.InteractionController.view (Runtime property descriptor)
- gui.impl.lobby.container_views.base.controllers.InteractionController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.controllers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.container_views.base.controllers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:31Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 24 relationships.
