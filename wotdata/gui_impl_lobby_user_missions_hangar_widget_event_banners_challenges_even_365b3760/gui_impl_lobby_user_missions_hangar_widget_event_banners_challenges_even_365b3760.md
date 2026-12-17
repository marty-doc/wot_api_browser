# gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:04Z
- Symbols: 94
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ChallengeTokenType", 
    "ChallengesBannerTooltip", 
    "ChallengesEventBanner", 
    "ChallengesMissions", 
    "EventBannerState", 
    "EventBannersContainer", 
    "HANGAR_ALIASES", 
    "IChallengesController", 
    "IEventsService", 
    "IItemsCache", 
    "R", 
    "StandardEventBanner", 
    "TIME_BEFORE_END_OF_EXPIRATION", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "getSettings", 
    "isChallengesBannerAvailable", 
    "setSettings", 
    "showChallenges", 
    "time_utils"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengeTokenType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "ATTEMPT", 
    "QUEST", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ChallengesBannerTooltip__challenges", 
    "_ChallengesBannerTooltip__eventsCache", 
    "_ChallengesBannerTooltip__fillInfo", 
    "_ChallengesBannerTooltip__getTimer", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._ChallengesBannerTooltip__fillInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/challenges_banner_tooltip.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._ChallengesBannerTooltip__getTimer

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/challenges_banner_tooltip.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/challenges_banner_tooltip.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/challenges_banner_tooltip.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "NAME", 
    "_ChallengesEventBanner__challenges", 
    "_ChallengesEventBanner__eventsService", 
    "_ChallengesEventBanner__getState", 
    "_ChallengesEventBanner__onUpdate", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "eventEndDate", 
    "inProgressDescription", 
    "onAppear", 
    "onAppearAnimationPlayed", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "showTimerBeforeEventEnd", 
    "startPersistentListening", 
    "stopPersistentListening", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner._ChallengesEventBanner__getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/challenges_event_banner.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner._ChallengesEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/challenges_event_banner.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/challenges_event_banner.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/challenges_event_banner.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onAppearAnimationPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/challenges_event_banner.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/challenges_event_banner.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/challenges_event_banner.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/challenges_event_banner.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.showTimerBeforeEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/challenges_event_banner.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.stopPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/challenges_event_banner.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesMissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CHALLENGES_BUNDLE_ANIMATION_SHOWN", 
    "CHALLENGES_BUNDLE_SHOWN", 
    "CHALLENGES_INFO_SHOWN", 
    "SETTINGS", 
    "VISITED_CHALLENGES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannerState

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannerState", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ALERT_MESSAGE_BLOCK", 
    "AMMUNITION_PANEL", 
    "AMMUNITION_PANEL_INJECT", 
    "AMMUNITION_SETUP_VIEW_INJECT", 
    "AMMUNITION_SETUP_VIEW_VEHICLE_PARAMS", 
    "BATTLEPASS_TANK_CAROUSEL", 
    "BATTLE_MATTERS_ENTRY_POINT", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CAROUSEL_EVENT_ENTRY_HOLDER", 
    "CHALLENGES_EVENT_BANNER", 
    "CREW_PANEL_INJECT", 
    "EPICBATTLE_TANK_CAROUSEL", 
    "EPIC_PRIME_TIME", 
    "EPIC_WIDGET", 
    "EVENT_BAN_INFO_COMPONENT", 
    "EVENT_COINS_COMPONENT", 
    "EVENT_CREW_BOOSTER_COMPONENT", 
    "EVENT_CREW_HEALING_COMPONENT", 
    "EVENT_QUESTS_COMPONENT", 
    "EVENT_TANK_RENT_COMPONENT", 
    "HE20_EVENT_ENTRY_POINT", 
    "HEADER", 
    "LIVE_OPS_WEB_EVENTS_ENTRY_POINT", 
    "MAPBOX_TANK_CAROUSEL", 
    "PERSONAL_RESERVES_WIDGET_INJECT", 
    "PLAYER_SATISFACTION_WIDGET", 
    "POST_PROGRESSION_CMP_INJECT", 
    "POST_PROGRESSION_INJECT", 
    "POST_PROGRESSION_VEHICLE_PARAMS", 
    "POST_PROGRESSION_VIEW", 
    "PRESTIGE_PROGRESS_WIDGET", 
    "PROGRESSIVE_REWARD_WIDGET", 
    "RANKED_PRIME_TIME", 
    "RANKED_TANK_CAROUSEL", 
    "RANKED_WIDGET", 
    "RESEARCH_PANEL", 
    "RESOURCE_WELL_EVENT_BANNER", 
    "SENIORITY_AWARDS_EVENT_BANNER", 
    "STRONGHOLD_EVENT_BANNER", 
    "TANK_CAROUSEL", 
    "TANK_CAROUSEL_UI", 
    "VEHICLE_PARAMETERS", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_MIXED", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NEGATIVE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NONE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_POSITIVE", 
    "VEH_PARAM_RENDERER_STATE_ADVANCED", 
    "VEH_PARAM_RENDERER_STATE_EXTRA", 
    "VEH_PARAM_RENDERER_STATE_LINE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_BOTTOM", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.activateChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.activeChallengeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.availableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.challengesAvailableForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getChallenge

- Kind: method
- Signature: (self, challengeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getChallengeProgress

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getNearestChallengeFinishTime

- Kind: method
- Signature: (self, challenges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenges"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getSoonEndingChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getSoonEndingChallengesForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getSortedChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getTimeToNearestChallengeEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getTimeToUpdateAvailableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.isChallengeCompleted

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.isEnoughMoneyForRestart

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.iterChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.restartChallenge

- Kind: method
- Signature: (self, challengeID, isFree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "challengeID", 
      "isFree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.surrenderChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.systemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.videosPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.TIME_BEFORE_END_OF_EXPIRATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.getSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingName", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/challenges/challenges_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.isChallengesBannerAvailable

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.setSettings

- Kind: function
- Signature: (settingName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingName", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_helpers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.showChallenges

- Kind: function
- Signature: (challengeID=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "challengeID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 279, 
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

- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengeTokenType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._ChallengesBannerTooltip__fillInfo (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._ChallengesBannerTooltip__getTimer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner._ChallengesEventBanner__getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner._ChallengesEventBanner__onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onAppear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.stopPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.ChallengesMissions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannerState — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannerState._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer.events (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController.systemConfig (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IChallengesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.getEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.getEntryData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.updateEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService.isAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.title (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner.StandardEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.challenges_event_banner — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:04Z | runtime_introspection | Read-only REPL inventory: 94 symbols and 90 relationships.
