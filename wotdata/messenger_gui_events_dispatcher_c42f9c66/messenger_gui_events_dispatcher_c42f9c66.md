# messenger.gui.events_dispatcher runtime API

- Module: messenger.gui.events_dispatcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:09Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### messenger.gui.events_dispatcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "LOG_ERROR", 
    "MESSENGER_VIEW_ALIAS", 
    "SFViewLoadParams", 
    "absolute_import", 
    "channel_num_gen", 
    "events", 
    "g_eventBus", 
    "getViewName", 
    "notifyCarousel", 
    "rqActivateChannel", 
    "rqActivateLazyChannel", 
    "rqDeactivateChannel", 
    "rqDeactivateLazyChannel", 
    "rqExitFromChannel", 
    "rqExitFromLazyChannel", 
    "setMessageFadingEnabled", 
    "showConnectToSecureChannelWindow", 
    "showLazyChannelWindow", 
    "showLobbyChannelWindow"
  ]
}

### messenger.gui.events_dispatcher.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### messenger.gui.events_dispatcher.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.events_dispatcher.MESSENGER_VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CHANNEL_COMPONENT", 
    "CHANNEL_MANAGEMENT_WINDOW", 
    "CONNECT_TO_SECURE_CHANNEL_WINDOW", 
    "FAQ_WINDOW", 
    "LAZY_CHANNEL_WINDOW", 
    "LOBBY_CHANNEL_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.events_dispatcher.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### messenger.gui.events_dispatcher.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.events_dispatcher.SFViewLoadParams"
}

### messenger.gui.events_dispatcher.getViewName

- Kind: function
- Signature: (viewAlias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.events_dispatcher.notifyCarousel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.events_dispatcher.rqActivateChannel

- Kind: function
- Signature: (clientID, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.events_dispatcher.rqActivateLazyChannel

- Kind: function
- Signature: (name, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.events_dispatcher.rqDeactivateChannel

- Kind: function
- Signature: (clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.events_dispatcher.rqDeactivateLazyChannel

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.events_dispatcher.rqExitFromChannel

- Kind: function
- Signature: (clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.events_dispatcher.rqExitFromLazyChannel

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.events_dispatcher.setMessageFadingEnabled

- Kind: function
- Signature: (isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.events_dispatcher.showConnectToSecureChannelWindow

- Kind: function
- Signature: (channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.events_dispatcher.showLazyChannelWindow

- Kind: function
- Signature: (clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.gui.events_dispatcher.showLobbyChannelWindow

- Kind: function
- Signature: (clientID)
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

- messenger.gui.events_dispatcher.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.events_dispatcher.MESSENGER_VIEW_ALIAS — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.events_dispatcher.SFViewLoadParams — DECLARES_PROPERTY → messenger.gui.events_dispatcher.SFViewLoadParams.uiImpl (Runtime property descriptor)
- messenger.gui.events_dispatcher.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- messenger.gui.events_dispatcher — IMPORTS → gui.shared.events (Runtime module namespace reference)
- messenger.gui.events_dispatcher — IMPORTS → messenger.ext.channel_num_gen (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:09Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 6 relationships.
