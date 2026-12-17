# notification.utils runtime API

- Module: notification.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:47Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### notification.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GFNotificationInject", 
    "IGuiLoader", 
    "WindowLayer", 
    "absolute_import", 
    "dependency", 
    "dynamicNotificationRegister", 
    "events", 
    "g_eventBus", 
    "typing"
  ]
}

### notification.utils.EVENT_BUS_SCOPE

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

### notification.utils.GFNotificationInject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### notification.utils.GFNotificationInject._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.utils.GFNotificationInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/gf_notification_inject.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.utils.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.utils.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

### notification.utils.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.utils.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.utils.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

### notification.utils.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.utils.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### notification.utils.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

### notification.utils.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

### notification.utils.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

### notification.utils.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

### notification.utils.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

### notification.utils.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

### notification.utils.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.utils.IGuiLoader"
}

### notification.utils.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### notification.utils.dynamicNotificationRegister

- Kind: function
- Signature: (owner, component, alias, gfViewName, isPopUp, linkageData, onDone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "owner", 
      "component", 
      "alias", 
      "gfViewName", 
      "isPopUp", 
      "linkageData", 
      "onDone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/utils.py", 
    "first_line": 16, 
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

- notification.utils.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.utils.GFNotificationInject — DECLARES_METHOD → notification.utils.GFNotificationInject._makeInjectView (Runtime class dictionary)
- notification.utils.GFNotificationInject — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- notification.utils.IGuiLoader — DECLARES_METHOD → notification.utils.IGuiLoader.fini (Runtime class dictionary)
- notification.utils.IGuiLoader — DECLARES_METHOD → notification.utils.IGuiLoader.init (Runtime class dictionary)
- notification.utils.IGuiLoader — DECLARES_PROPERTY → notification.utils.IGuiLoader.entitiesFactory (Runtime property descriptor)
- notification.utils.IGuiLoader — DECLARES_PROPERTY → notification.utils.IGuiLoader.formatters (Runtime property descriptor)
- notification.utils.IGuiLoader — DECLARES_PROPERTY → notification.utils.IGuiLoader.layoutManager (Runtime property descriptor)
- notification.utils.IGuiLoader — DECLARES_PROPERTY → notification.utils.IGuiLoader.resourceManager (Runtime property descriptor)
- notification.utils.IGuiLoader — DECLARES_PROPERTY → notification.utils.IGuiLoader.scale (Runtime property descriptor)
- notification.utils.IGuiLoader — DECLARES_PROPERTY → notification.utils.IGuiLoader.systemLocale (Runtime property descriptor)
- notification.utils.IGuiLoader — DECLARES_PROPERTY → notification.utils.IGuiLoader.tutorial (Runtime property descriptor)
- notification.utils.IGuiLoader — DECLARES_PROPERTY → notification.utils.IGuiLoader.uiLogger (Runtime property descriptor)
- notification.utils.IGuiLoader — DECLARES_PROPERTY → notification.utils.IGuiLoader.windowsManager (Runtime property descriptor)
- notification.utils.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- notification.utils.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.utils — IMPORTS → gui.shared.events (Runtime module namespace reference)
- notification.utils — IMPORTS → helpers.dependency (Runtime module namespace reference)
- notification.utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:47Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 19 relationships.
