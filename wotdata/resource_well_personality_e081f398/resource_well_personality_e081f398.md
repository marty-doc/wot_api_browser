# resource_well_personality runtime API

- Module: resource_well_personality
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:03Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### resource_well_personality

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "attribute_count": 6, 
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
  "owner_class": "resource_well_personality.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.EventBannersContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.ResourceWellEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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
  "owner_class": "resource_well_personality.ResourceWellEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/event_banner.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.ResourceWellEventBanner._ResourceWellEventBanner__getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.ResourceWellEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/event_banner.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.ResourceWellEventBanner._ResourceWellEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.ResourceWellEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/event_banner.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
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
  "owner_class": "resource_well_personality.ResourceWellEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/event_banner.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "resource_well_personality.ResourceWellEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/event_banner.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.ResourceWellEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.ResourceWellEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/event_banner.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.ResourceWellEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.ResourceWellEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/event_banner.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "resource_well_personality.ResourceWellEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/impl/lobby/feature/event_banner.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 2, 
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
  "owner_class": "resource_well_personality.ResourceWellRewardHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/award_controller_handlers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.ResourceWellRewardHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well_personality.ResourceWellRewardHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/award_controller_handlers.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well_personality.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well_personality.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.isResourceWellEventBannerAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_well_personality.preInit

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well_personality.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.registerAwardControllerHandlers

- Kind: function
- Signature: (handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "handlers"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.registerBannerEntryPointValidator

- Kind: function
- Signature: (alias, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "alias", 
      "validator"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.registerResourceWellController

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/game_control/__init__.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.registerResourceWellMessengerFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/messenger/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.registerResourceWellNotifications

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/notification/__init__.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.registerResourceWellOpenTabWebApi

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/web/resource_well_w2c.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.registerResourceWellScaleform

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well/gui/Scaleform/__init__.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_well_personality.start

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "resource_well/scripts/client/resource_well_personality.py", 
    "first_line": 31, 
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

- 2026-12-17T13:12:03Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 28 relationships.
