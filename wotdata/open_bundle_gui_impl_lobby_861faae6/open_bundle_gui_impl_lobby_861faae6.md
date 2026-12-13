# open_bundle.gui.impl.lobby runtime API

- Module: open_bundle.gui.impl.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:00Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### open_bundle.gui.impl.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "EventBannersContainer", 
    "OPEN_BUNDLE_ENTRY_POINT_NAME", 
    "OpenBundleEventBanner", 
    "absolute_import", 
    "decorators", 
    "event_banner", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "isOpenBundleEntryPointAvailable", 
    "main_view", 
    "notifications", 
    "registerBannerEntryPointValidator", 
    "registerEventBanners", 
    "sounds", 
    "states", 
    "tooltips"
  ]
}

### open_bundle.gui.impl.lobby.EventBannersContainer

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

### open_bundle.gui.impl.lobby.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.EventBannersContainer"
}

### open_bundle.gui.impl.lobby.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.EventBannersContainer"
}

### open_bundle.gui.impl.lobby.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.EventBannersContainer"
}

### open_bundle.gui.impl.lobby.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.EventBannersContainer"
}

### open_bundle.gui.impl.lobby.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.EventBannersContainer"
}

### open_bundle.gui.impl.lobby.OPEN_BUNDLE_ENTRY_POINT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "NAME", 
    "_OpenBundleEventBanner__eventsService", 
    "_OpenBundleEventBanner__getState", 
    "_OpenBundleEventBanner__getText", 
    "_OpenBundleEventBanner__onUpdate", 
    "_OpenBundleEventBanner__openBundle", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "showTimerBeforeEventEnd", 
    "timerValue", 
    "title"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner._OpenBundleEventBanner__getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner._OpenBundleEventBanner__getText

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner._OpenBundleEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.showTimerBeforeEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.OpenBundleEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.OpenBundleEventBanner"
}

### open_bundle.gui.impl.lobby.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.getStateMachineRegistrators

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.getViewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.isOpenBundleEntryPointAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.registerBannerEntryPointValidator

- Kind: function
- Signature: (alias, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### open_bundle.gui.impl.lobby.registerEventBanners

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

- open_bundle.gui.impl.lobby.EventBannersContainer — DECLARES_METHOD → open_bundle.gui.impl.lobby.EventBannersContainer.getEventBanner (Runtime class dictionary)
- open_bundle.gui.impl.lobby.EventBannersContainer — DECLARES_METHOD → open_bundle.gui.impl.lobby.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- open_bundle.gui.impl.lobby.EventBannersContainer — DECLARES_METHOD → open_bundle.gui.impl.lobby.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- open_bundle.gui.impl.lobby.EventBannersContainer — DECLARES_METHOD → open_bundle.gui.impl.lobby.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- open_bundle.gui.impl.lobby.EventBannersContainer — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.EventBannersContainer.events (Runtime property descriptor)
- open_bundle.gui.impl.lobby.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.OpenBundleEventBanner._OpenBundleEventBanner__getState (Runtime class dictionary)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.OpenBundleEventBanner._OpenBundleEventBanner__getText (Runtime class dictionary)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.OpenBundleEventBanner._OpenBundleEventBanner__onUpdate (Runtime class dictionary)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.OpenBundleEventBanner.createToolTipContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.OpenBundleEventBanner.onAppear (Runtime class dictionary)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.OpenBundleEventBanner.onClick (Runtime class dictionary)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.OpenBundleEventBanner.onDisappear (Runtime class dictionary)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_METHOD → open_bundle.gui.impl.lobby.OpenBundleEventBanner.prepare (Runtime class dictionary)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.OpenBundleEventBanner.bannerState (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.OpenBundleEventBanner.borderColor (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.OpenBundleEventBanner.iconsPath (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.OpenBundleEventBanner.inProgressDescription (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.OpenBundleEventBanner.introDescription (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.OpenBundleEventBanner.playAppearAnim (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.OpenBundleEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.OpenBundleEventBanner.timerValue (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — DECLARES_PROPERTY → open_bundle.gui.impl.lobby.OpenBundleEventBanner.title (Runtime property descriptor)
- open_bundle.gui.impl.lobby.OpenBundleEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- open_bundle.gui.impl.lobby — IMPORTS → open_bundle.gui.impl.lobby.decorators (Runtime module namespace reference)
- open_bundle.gui.impl.lobby — IMPORTS → open_bundle.gui.impl.lobby.event_banner (Runtime module namespace reference)
- open_bundle.gui.impl.lobby — IMPORTS → open_bundle.gui.impl.lobby.main_view (Runtime module namespace reference)
- open_bundle.gui.impl.lobby — IMPORTS → open_bundle.gui.impl.lobby.notifications (Runtime module namespace reference)
- open_bundle.gui.impl.lobby — IMPORTS → open_bundle.gui.impl.lobby.sounds (Runtime module namespace reference)
- open_bundle.gui.impl.lobby — IMPORTS → open_bundle.gui.impl.lobby.states (Runtime module namespace reference)
- open_bundle.gui.impl.lobby — IMPORTS → open_bundle.gui.impl.lobby.tooltips (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:00Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 31 relationships.
