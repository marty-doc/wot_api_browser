# gui.impl.lobby.gf_notifications.gf_notification_inject runtime API

- Module: gui.impl.lobby.gf_notifications.gf_notification_inject
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:59:01Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.impl.lobby.gf_notifications.gf_notification_inject

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "GFNotificationInject", 
    "InjectComponentAdaptor", 
    "PresentersFactory", 
    "_logger", 
    "collectGamefaceNotifications", 
    "logging"
  ]
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.GFNotificationInject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.GFNotificationInject._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.GFNotificationInject"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._createInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._destroyInjected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._injectView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor.getInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.PresentersFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.PresentersFactory.get

- Kind: method
- Signature: (gfTemplate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.gf_notification_inject.PresentersFactory"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.gf_notifications.gf_notification_inject.collectGamefaceNotifications

- Kind: function
- Signature: ()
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

- gui.impl.lobby.gf_notifications.gf_notification_inject.GFNotificationInject — DECLARES_METHOD → gui.impl.lobby.gf_notifications.gf_notification_inject.GFNotificationInject._makeInjectView (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.gf_notification_inject.GFNotificationInject — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor — DECLARES_PROPERTY → gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.impl.lobby.gf_notifications.gf_notification_inject.InjectComponentAdaptor — INHERITS → gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.gf_notification_inject.PresentersFactory — DECLARES_METHOD → gui.impl.lobby.gf_notifications.gf_notification_inject.PresentersFactory.get (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.gf_notification_inject.PresentersFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.gf_notification_inject — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.gf_notifications.gf_notification_inject — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:01Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
