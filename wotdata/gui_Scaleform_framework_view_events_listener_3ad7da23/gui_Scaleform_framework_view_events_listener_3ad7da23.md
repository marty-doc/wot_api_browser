# gui.Scaleform.framework.view_events_listener runtime API

- Module: gui.Scaleform.framework.view_events_listener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:40Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.view_events_listener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ChainItem", 
    "EVENT_BUS_SCOPE", 
    "EventSystemEntity", 
    "LOG_UNEXPECTED", 
    "SFViewLoadParams", 
    "ViewEventType", 
    "ViewEventsListener", 
    "ViewLoadMode", 
    "_EVENT_HANDLERS", 
    "_destroyGuiImplViewEventHandler", 
    "_destroyViewEventHandler", 
    "_loadGuiImplViewEventHandler", 
    "_loadViewEventHandler", 
    "_loadViewsChainEventHandler", 
    "_preLoadViewEventHandler", 
    "absolute_import"
  ]
}

### gui.Scaleform.framework.view_events_listener.ChainItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "kwargs", 
    "loadParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.view_events_listener.EVENT_BUS_SCOPE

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

### gui.Scaleform.framework.view_events_listener.EventSystemEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

### gui.Scaleform.framework.view_events_listener.EventSystemEntity.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.view_events_listener.EventSystemEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener.EventSystemEntity.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.view_events_listener.EventSystemEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener.EventSystemEntity.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.view_events_listener.EventSystemEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener.EventSystemEntity.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.view_events_listener.EventSystemEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "handler", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener.EventSystemEntity.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.view_events_listener.EventSystemEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "restriction", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/EventSystemEntity.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener.LOG_UNEXPECTED

- Kind: function
- Signature: (msg, *kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.framework.view_events_listener.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.view_events_listener.SFViewLoadParams"
}

### gui.Scaleform.framework.view_events_listener.ViewEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DESTROY_GUI_IMPL_VIEW", 
    "DESTROY_VIEW", 
    "LOAD_GUI_IMPL_VIEW", 
    "LOAD_VIEW", 
    "LOAD_VIEWS_CHAIN", 
    "PRELOAD_VIEW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.view_events_listener.ViewEventsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_addListeners", 
    "_dispose", 
    "_handleEvent", 
    "_populate", 
    "_removeListeners", 
    "addWaitingEvent", 
    "handleEvent", 
    "handleWaitingEvents"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.Scaleform.framework.view_events_listener.ViewEventsListener._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_events_listener.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener.ViewEventsListener._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_events_listener.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener.ViewEventsListener._handleEvent

- Kind: method
- Signature: (self, e)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "e"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_events_listener.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener.ViewEventsListener._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_events_listener.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener.ViewEventsListener._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_events_listener.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener.ViewEventsListener.addWaitingEvent

- Kind: method
- Signature: (self, e)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "e"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_events_listener.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener.ViewEventsListener.handleEvent

- Kind: method
- Signature: (self, e)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "e"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_events_listener.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener.ViewEventsListener.handleWaitingEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.view_events_listener.ViewEventsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_events_listener.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener.ViewLoadMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DEFAULT", 
    "PRELOAD"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.view_events_listener._destroyGuiImplViewEventHandler

- Kind: function
- Signature: (app, e)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "app", 
      "e"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_events_listener.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener._destroyViewEventHandler

- Kind: function
- Signature: (app, e)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "app", 
      "e"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_events_listener.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener._loadGuiImplViewEventHandler

- Kind: function
- Signature: (app, e)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "app", 
      "e"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_events_listener.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener._loadViewEventHandler

- Kind: function
- Signature: (app, e)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "app", 
      "e"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_events_listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener._loadViewsChainEventHandler

- Kind: function
- Signature: (app, e)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "app", 
      "e"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_events_listener.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.view_events_listener._preLoadViewEventHandler

- Kind: function
- Signature: (app, e)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "app", 
      "e"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/view_events_listener.py", 
    "first_line": 20, 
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

- gui.Scaleform.framework.view_events_listener.ChainItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.view_events_listener.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.view_events_listener.EventSystemEntity — DECLARES_METHOD → gui.Scaleform.framework.view_events_listener.EventSystemEntity.addListener (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.EventSystemEntity — DECLARES_METHOD → gui.Scaleform.framework.view_events_listener.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.EventSystemEntity — DECLARES_METHOD → gui.Scaleform.framework.view_events_listener.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.EventSystemEntity — DECLARES_METHOD → gui.Scaleform.framework.view_events_listener.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.EventSystemEntity — DECLARES_METHOD → gui.Scaleform.framework.view_events_listener.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.EventSystemEntity — INHERITS → gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.Scaleform.framework.view_events_listener.SFViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.framework.view_events_listener.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.framework.view_events_listener.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.framework.view_events_listener.ViewEventType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.view_events_listener.ViewEventsListener._addListeners (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.view_events_listener.ViewEventsListener._dispose (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.view_events_listener.ViewEventsListener._handleEvent (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.view_events_listener.ViewEventsListener._populate (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.view_events_listener.ViewEventsListener._removeListeners (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.view_events_listener.ViewEventsListener.addWaitingEvent (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.view_events_listener.ViewEventsListener.handleEvent (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener — DECLARES_METHOD → gui.Scaleform.framework.view_events_listener.ViewEventsListener.handleWaitingEvents (Runtime class dictionary)
- gui.Scaleform.framework.view_events_listener.ViewEventsListener — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.framework.view_events_listener.ViewLoadMode — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:40Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 21 relationships.
