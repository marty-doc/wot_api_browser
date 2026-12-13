# resource_well_personality runtime API

- Module: resource_well_personality
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:45Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### resource_well_personality

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "EventBannersContainer", 
    "ResourceWellEventBanner", 
    "ResourceWellRewardHandler", 
    "absolute_import", 
    "fini", 
    "init", 
    "isResourceWellEventBannerAvailable", 
    "preInit", 
    "registerAwardControllerHandlers", 
    "registerBannerEntryPointValidator", 
    "registerResourceWellController", 
    "registerResourceWellMessengerFormatter", 
    "registerResourceWellNotifications", 
    "registerResourceWellOpenTabWebApi", 
    "registerResourceWellScaleform", 
    "start"
  ]
}

### resource_well_personality.EventBannersContainer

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

### resource_well_personality.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.EventBannersContainer"
}

### resource_well_personality.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.EventBannersContainer"
}

### resource_well_personality.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.EventBannersContainer"
}

### resource_well_personality.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.EventBannersContainer"
}

### resource_well_personality.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.EventBannersContainer"
}

### resource_well_personality.ResourceWellEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "NAME", 
    "_ResourceWellEventBanner__eventsService", 
    "_ResourceWellEventBanner__getDescriptionText", 
    "_ResourceWellEventBanner__getState", 
    "_ResourceWellEventBanner__onUpdate", 
    "_ResourceWellEventBanner__resourceWell", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "showTimerBeforeEventEnd", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### resource_well_personality.ResourceWellEventBanner._ResourceWellEventBanner__getDescriptionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner._ResourceWellEventBanner__getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner._ResourceWellEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner.showTimerBeforeEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well_personality.ResourceWellEventBanner"
}

### resource_well_personality.ResourceWellRewardHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

### resource_well_personality.ResourceWellRewardHandler._needToShowAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.ResourceWellRewardHandler"
}

### resource_well_personality.ResourceWellRewardHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.ResourceWellRewardHandler"
}

### resource_well_personality.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well_personality.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well_personality.isResourceWellEventBannerAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well_personality.preInit

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well_personality.registerAwardControllerHandlers

- Kind: function
- Signature: (handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well_personality.registerBannerEntryPointValidator

- Kind: function
- Signature: (alias, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well_personality.registerResourceWellController

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well_personality.registerResourceWellMessengerFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well_personality.registerResourceWellNotifications

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well_personality.registerResourceWellOpenTabWebApi

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well_personality.registerResourceWellScaleform

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well_personality.start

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

- resource_well_personality.EventBannersContainer — DECLARES_METHOD → resource_well_personality.EventBannersContainer.getEventBanner (Runtime class dictionary)
- resource_well_personality.EventBannersContainer — DECLARES_METHOD → resource_well_personality.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- resource_well_personality.EventBannersContainer — DECLARES_METHOD → resource_well_personality.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- resource_well_personality.EventBannersContainer — DECLARES_METHOD → resource_well_personality.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- resource_well_personality.EventBannersContainer — DECLARES_PROPERTY → resource_well_personality.EventBannersContainer.events (Runtime property descriptor)
- resource_well_personality.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well_personality.ResourceWellEventBanner — DECLARES_METHOD → resource_well_personality.ResourceWellEventBanner._ResourceWellEventBanner__getDescriptionText (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner — DECLARES_METHOD → resource_well_personality.ResourceWellEventBanner._ResourceWellEventBanner__getState (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner — DECLARES_METHOD → resource_well_personality.ResourceWellEventBanner._ResourceWellEventBanner__onUpdate (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner — DECLARES_METHOD → resource_well_personality.ResourceWellEventBanner.createToolTipContent (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner — DECLARES_METHOD → resource_well_personality.ResourceWellEventBanner.onAppear (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner — DECLARES_METHOD → resource_well_personality.ResourceWellEventBanner.onClick (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner — DECLARES_METHOD → resource_well_personality.ResourceWellEventBanner.onDisappear (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner — DECLARES_METHOD → resource_well_personality.ResourceWellEventBanner.prepare (Runtime class dictionary)
- resource_well_personality.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well_personality.ResourceWellEventBanner.bannerState (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well_personality.ResourceWellEventBanner.borderColor (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well_personality.ResourceWellEventBanner.eventEndDate (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well_personality.ResourceWellEventBanner.eventStartDate (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well_personality.ResourceWellEventBanner.inProgressDescription (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well_personality.ResourceWellEventBanner.introDescription (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well_personality.ResourceWellEventBanner.isMode (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well_personality.ResourceWellEventBanner.playAppearAnim (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well_personality.ResourceWellEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner — DECLARES_PROPERTY → resource_well_personality.ResourceWellEventBanner.timerValue (Runtime property descriptor)
- resource_well_personality.ResourceWellEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- resource_well_personality.ResourceWellRewardHandler — DECLARES_METHOD → resource_well_personality.ResourceWellRewardHandler._needToShowAward (Runtime class dictionary)
- resource_well_personality.ResourceWellRewardHandler — DECLARES_METHOD → resource_well_personality.ResourceWellRewardHandler._showAward (Runtime class dictionary)
- resource_well_personality.ResourceWellRewardHandler — INHERITS → gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:45Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 28 relationships.
