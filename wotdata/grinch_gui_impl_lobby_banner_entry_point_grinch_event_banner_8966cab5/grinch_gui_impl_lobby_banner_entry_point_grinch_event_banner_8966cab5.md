# grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner runtime API

- Module: grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:26Z
- Symbols: 105
- Resources: 0

## Runtime symbols

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "EventBannerState", 
    "EventBannerTooltipView", 
    "EventBannersContainer", 
    "GRINCH_HANGAR_ALIASES", 
    "GrinchEventBanner", 
    "IEventsService", 
    "IGrinchController", 
    "IGrinchProgressionController", 
    "IPerformanceAnalyzer", 
    "Notifiable", 
    "PERFORMANCE_MAP", 
    "PerformanceRiskEnum", 
    "SELECTOR_BATTLE_TYPES", 
    "StandardEventBanner", 
    "absolute_import", 
    "dependency", 
    "grinch_banner_entry_point", 
    "isBannerSeen", 
    "isKnownBattleType", 
    "setBannerSeen", 
    "time_utils", 
    "typing"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/constants/event_banner_state.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_bannerState", 
    "_grinchCtrl", 
    "_grinchProgressionCtrl", 
    "_isBattlesFinished", 
    "_isCompleted", 
    "_onLoading", 
    "_performanceRisk", 
    "_timerValue", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/event_banner_tooltip.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer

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

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer", 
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

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GRINCH_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "GRINCH_ENTRY_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "NAME", 
    "_eventsService", 
    "_getTimeLeft", 
    "_grinchCtrl", 
    "_grinchProgressionCtrl", 
    "_onUpdate", 
    "_performanceAnalyzer", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "hasRewards", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner._getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_event_banner.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner._onUpdate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_event_banner.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_event_banner.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_event_banner.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_event_banner.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_event_banner.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_event_banner.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterId", 
      "stepId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IPerformanceAnalyzer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getPerformanceGroup"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IPerformanceAnalyzer.getPerformanceGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IPerformanceAnalyzer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupLimitMap", 
      "defaultGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "grinch/scripts/client/grinch/skeletons/performance_analyzer.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.PerformanceRiskEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGHRISK", 
    "LOWRISK", 
    "MEDIUMRISK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "bannerState", 
    "borderColor", 
    "eventEndDate", 
    "eventStartDate", 
    "fillModel", 
    "hasRewards", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "playAppearAnim", 
    "timerText", 
    "timerValue", 
    "title", 
    "videosPath"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner"
  ]
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/standard_event_banner.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.videosPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.isBannerSeen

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
    "filename": "grinch/scripts/client/GrinchAccountSettings.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.isKnownBattleType

- Kind: function
- Signature: (bType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/SelectorBattleTypesUtils.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.setBannerSeen

- Kind: function
- Signature: (seen=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seen"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "grinch/scripts/client/GrinchAccountSettings.py", 
    "first_line": 33, 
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

- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerState — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerState._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView.viewModel (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.events (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GRINCH_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner._getTimeLeft (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner._onUpdate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.createToolTipContent (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.onAppear (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.onClick (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.onDisappear (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.prepare (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.bannerState (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.borderColor (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.eventEndDate (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.eventStartDate (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.hasRewards (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.isMode (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.playAppearAnim (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.timerValue (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.getEntries (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.getEntryData (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.startListening (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.stopListening (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.updateEntries (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.isAvailable (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.token (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IPerformanceAnalyzer — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IPerformanceAnalyzer.getPerformanceGroup (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IPerformanceAnalyzer — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.addNotificator (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.addNotificators (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.clearNotification (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.startNotification (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.stopNotification (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.PerformanceRiskEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — DECLARES_METHOD → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.title (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — DECLARES_PROPERTY → grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner — IMPORTS → grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point (Runtime module namespace reference)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:26Z | runtime_introspection | Read-only REPL inventory: 105 symbols and 107 relationships.
