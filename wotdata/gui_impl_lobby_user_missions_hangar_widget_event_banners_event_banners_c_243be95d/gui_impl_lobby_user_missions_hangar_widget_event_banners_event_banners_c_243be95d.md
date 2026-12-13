# gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:57Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "Event", 
    "EventBannersContainer", 
    "SoftException", 
    "absolute_import", 
    "dependency", 
    "g_systemEvents", 
    "typing", 
    "viewvalues"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_instance", 
    "events", 
    "getEventBanner", 
    "registerEventBanner", 
    "startPersistentListening", 
    "unregisterEventBanner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.g_systemEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "onDependencyConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onFestivityConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDependenciesReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBeforeSend", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "system_events.SystemEvents"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer.getEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer.events (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container — EXPOSES_RUNTIME_INSTANCE → system_events.SystemEvents (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.event_banners_container — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:57Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 11 relationships.
