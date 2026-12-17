# gui.impl.lobby.user_missions.hangar_widget.services.events_service runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.services.events_service
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:15Z
- Symbols: 242
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.services.events_service

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "ChallengesEventBanner", 
    "Event", 
    "EventBannersContainer", 
    "EventsService", 
    "IEventsNotificationsController", 
    "IEventsService", 
    "IItemsCache", 
    "ILobbyContext", 
    "IntegratedAuctionEventBanner", 
    "List", 
    "Notifiable", 
    "ONE_DAY", 
    "PM4EventBunner", 
    "QUEUE_TYPE", 
    "RetroHoLbEventBanner", 
    "SeniorityAwardsEventBanner", 
    "ServiceEvents", 
    "SimpleNotifier", 
    "StrongholdEventBanner", 
    "_EntryPointData", 
    "_HANGAR_ENTRY_POINTS", 
    "_SECONDS_BEFORE_UPDATE", 
    "_logger", 
    "_seniorityAwardsBannerCls", 
    "absolute_import", 
    "chain", 
    "collectBannerEntryPointValidator", 
    "collectSeniorityAwardsBannerClass", 
    "dependency", 
    "g_clanCache", 
    "g_playerEvents", 
    "getServerUTCTime", 
    "getTimestampByStrDate", 
    "getWeightByEventName", 
    "isAuctionEventBannerAvailable", 
    "isChallengesBannerAvailable", 
    "isPM4BannerAvailable", 
    "isRetroHoLbBannerAvailable", 
    "isStrongholdEventBannerAvailable", 
    "json", 
    "logging", 
    "registerBannerEntryPointValidator", 
    "umgEventsConfigSchema", 
    "viewvalues"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner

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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner._ChallengesEventBanner__getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner._ChallengesEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onAppearAnimationPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.showTimerBeforeEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.stopPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer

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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_EventsService__entries", 
    "_EventsService__getCooldownForUpdate", 
    "_EventsService__handleNotifications", 
    "_EventsService__isQueueSelected", 
    "_EventsService__itemsCache", 
    "_EventsService__lobbyContext", 
    "_EventsService__notificationsCtrl", 
    "_EventsService__onCacheResync", 
    "_EventsService__onConfigModelUpdated", 
    "_EventsService__onEventNotification", 
    "_EventsService__onServerSettingsChanged", 
    "_EventsService__onStrongholdEventUpdated", 
    "_EventsService__onUpdateNotify", 
    "_EventsService__onUpdateSettings", 
    "_EventsService__serverSettings", 
    "_EventsService__updateEntries", 
    "_isQueueEnabled", 
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onPrbEntitySwitched", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.services.IEventsService", 
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.impl.lobby.user_missions.hangar_widget.services.service_events.ServiceEvents"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__getCooldownForUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__handleNotifications

- Kind: method
- Signature: (self, notifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notifications"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__isQueueSelected

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onCacheResync

- Kind: method
- Signature: (self, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onEventNotification

- Kind: method
- Signature: (self, added, removed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "added", 
      "removed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onStrongholdEventUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onUpdateNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onUpdateSettings

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._isQueueEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.getEntryData

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsNotificationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getEventsNotifications", 
    "onEventNotificationsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsNotificationsController.getEventsNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsNotificationsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService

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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache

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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "NAME", 
    "_IntegratedAuctionEventBanner__auctionStart", 
    "_IntegratedAuctionEventBanner__eventsService", 
    "_IntegratedAuctionEventBanner__getState", 
    "_IntegratedAuctionEventBanner__getTimeToUpdate", 
    "_IntegratedAuctionEventBanner__onUpdate", 
    "_IntegratedAuctionEventBanner__timeRemaining", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "onAppearAnimationPlayed", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "timerText", 
    "timerValue"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__auctionStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/integrated_auction/auction_event_banner.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/integrated_auction/auction_event_banner.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getTimeToUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/integrated_auction/auction_event_banner.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/integrated_auction/auction_event_banner.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__timeRemaining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/integrated_auction/auction_event_banner.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/integrated_auction/auction_event_banner.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.onAppearAnimationPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/integrated_auction/auction_event_banner.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/integrated_auction/auction_event_banner.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/integrated_auction/auction_event_banner.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/integrated_auction/auction_event_banner.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable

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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "NAME", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "introDescription", 
    "onAppearAnimationPlayed", 
    "onClick", 
    "playAppearAnim"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/pm4_event_banner.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.onAppearAnimationPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/pm4_event_banner.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/pm4_event_banner.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "NAME", 
    "_RetroHoLbEventBanner__eventsService", 
    "_RetroHoLbEventBanner__getBannerState", 
    "_RetroHoLbEventBanner__getTimeToUpdate", 
    "_RetroHoLbEventBanner__isEndingSoon", 
    "_RetroHoLbEventBanner__lootBoxes", 
    "_RetroHoLbEventBanner__onUpdate", 
    "bannerState", 
    "borderColor", 
    "eventEndDate", 
    "eventStartDate", 
    "hasTooltip", 
    "inProgressDescription", 
    "introDescription", 
    "onAppearAnimationPlayed", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "showTimerBeforeEventEnd", 
    "startPersistentListening", 
    "stopPersistentListening", 
    "timerValue", 
    "title"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner._RetroHoLbEventBanner__getBannerState

- Kind: method
- Signature: (endDate, currentTime, isIntroSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "endDate", 
      "currentTime", 
      "isIntroSeen"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner._RetroHoLbEventBanner__getTimeToUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner._RetroHoLbEventBanner__isEndingSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner._RetroHoLbEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.hasTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.onAppearAnimationPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.showTimerBeforeEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.stopPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/retro_ho_lb_event_banner.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "NAME", 
    "_SeniorityAwardsEventBanner__isBannerSettingSet", 
    "_SeniorityAwardsEventBanner__setBannerSetting", 
    "_eventsService", 
    "_getState", 
    "_hasRewardsToClaim", 
    "_onUpdate", 
    "_seniorityCtrl", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isBannerAvailable", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "title"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__isBannerSettingSet

- Kind: method
- Signature: (self, settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__setBannerSetting

- Kind: method
- Signature: (self, settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._hasRewardsToClaim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.isBannerAvailable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ServiceEvents__onAccountBecomeNonPlayer", 
    "_ServiceEvents__onLobbyInited", 
    "startListening", 
    "startServiceEvents", 
    "stopListening", 
    "stopServiceEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents._ServiceEvents__onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/service_events.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents._ServiceEvents__onLobbyInited

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/service_events.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/service_events.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.startServiceEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/service_events.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/service_events.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.stopServiceEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/service_events.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "NAME", 
    "_StrongholdEventBanner__eventsService", 
    "_StrongholdEventBanner__getCurrentPrimeTime", 
    "_StrongholdEventBanner__getState", 
    "_StrongholdEventBanner__getTimeToNextAction", 
    "_StrongholdEventBanner__isEventActive", 
    "_StrongholdEventBanner__lobbyContext", 
    "_StrongholdEventBanner__onDataFailed", 
    "_StrongholdEventBanner__onServerSettingsChanged", 
    "_StrongholdEventBanner__onUpdate", 
    "_StrongholdEventBanner__settingsCore", 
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
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__getCurrentPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_banner.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_banner.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__getTimeToNextAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_banner.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__isEventActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_banner.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__onDataFailed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_banner.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_banner.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_banner.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_banner.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_banner.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_banner.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_banner.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.showTimerBeforeEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_EntryPointData__isValidData", 
    "data", 
    "endDate", 
    "id", 
    "isEarlyDate", 
    "isEnabledByValidator", 
    "isExpiredDate", 
    "isValidData", 
    "isValidDateForCreation", 
    "startDate", 
    "updateValidData", 
    "weight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isEarlyDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isEnabledByValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isExpiredDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isValidData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isValidDateForCreation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.updateValidData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._HANGAR_ENTRY_POINTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._SECONDS_BEFORE_UPDATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._logger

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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_WDRSeniorityAwardsEventBanner__getTimeToUpdate", 
    "_WDRSeniorityAwardsEventBanner__oneTimeGiftController", 
    "_getState", 
    "_onUpdate", 
    "createToolTipContent", 
    "eventEndDate", 
    "inProgressDescription", 
    "isBannerAvailable", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "prepare", 
    "timerValue", 
    "update"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls._WDRSeniorityAwardsEventBanner__getTimeToUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls._onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.isBannerAvailable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.collectBannerEntryPointValidator

- Kind: function
- Signature: (alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.collectSeniorityAwardsBannerClass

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.g_clanCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.getServerUTCTime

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
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.getTimestampByStrDate

- Kind: function
- Signature: (dateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.getWeightByEventName

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/events_service.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.isAuctionEventBannerAvailable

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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.isChallengesBannerAvailable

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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.isPM4BannerAvailable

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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.isRetroHoLbBannerAvailable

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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.isStrongholdEventBannerAvailable

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_helpers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.registerBannerEntryPointValidator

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

### gui.impl.lobby.user_missions.hangar_widget.services.events_service.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner._ChallengesEventBanner__getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner._ChallengesEventBanner__onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onAppear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.stopPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ChallengesEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.getEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer.events (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__getCooldownForUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__handleNotifications (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__isQueueSelected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onEventNotification (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onStrongholdEventUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onUpdateNotify (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__onUpdateSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._EventsService__updateEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService._isQueueEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.getEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.getEntryData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.updateEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService.isAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — INHERITS → gui.impl.lobby.user_missions.hangar_widget.services.IEventsService (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — INHERITS → gui.impl.lobby.user_missions.hangar_widget.services.service_events.ServiceEvents (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.EventsService — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsNotificationsController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsNotificationsController.getEventsNotifications (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsNotificationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.getEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.getEntryData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.updateEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService.isAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__auctionStart (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__getTimeToUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner._IntegratedAuctionEventBanner__timeRemaining (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.timerText (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.IntegratedAuctionEventBanner — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.addNotificator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.addNotificators (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.clearNotification (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.startNotification (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable.stopNotification (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.onAppearAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.PM4EventBunner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner._RetroHoLbEventBanner__getBannerState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner._RetroHoLbEventBanner__getTimeToUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner._RetroHoLbEventBanner__isEndingSoon (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner._RetroHoLbEventBanner__onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.stopPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.eventStartDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.hasTooltip (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner.title (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.RetroHoLbEventBanner — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__isBannerSettingSet (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__setBannerSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._hasRewardsToClaim (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner._onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.isBannerAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.onAppear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner.title (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SeniorityAwardsEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents._ServiceEvents__onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents._ServiceEvents__onLobbyInited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.startServiceEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents.stopServiceEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.ServiceEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SimpleNotifier — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__getCurrentPrimeTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__getTimeToNextAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__isEventActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__onDataFailed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner._StrongholdEventBanner__onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.onAppear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.eventStartDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.isMode (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.StrongholdEventBanner — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isEarlyDate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isEnabledByValidator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isExpiredDate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isValidData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.isValidDateForCreation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData.updateValidData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._EntryPointData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls._WDRSeniorityAwardsEventBanner__getTimeToUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls._getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls._onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.isBannerAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.onAppear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service._seniorityAwardsBannerCls — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service — EXPOSES_RUNTIME_INSTANCE → gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service — IMPORTS → json (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.events_service — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:15Z | runtime_introspection | Read-only REPL inventory: 242 symbols and 236 relationships.
