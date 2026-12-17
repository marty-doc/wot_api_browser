# gui.impl.lobby.stronghold_event.stronghold_event_banner runtime API

- Module: gui.impl.lobby.stronghold_event.stronghold_event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:18Z
- Symbols: 134
- Resources: 0

## Runtime symbols

### gui.impl.lobby.stronghold_event.stronghold_event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ClansConfig", 
    "EventBannerState", 
    "EventBannersContainer", 
    "HANGAR_ALIASES", 
    "IEventsService", 
    "ILobbyContext", 
    "ISettingsCore", 
    "Notifiable", 
    "R", 
    "SimpleNotifier", 
    "StandardEventBanner", 
    "StrongholdEvent", 
    "StrongholdEventBanner", 
    "StrongholdEventBannerTooltip", 
    "Tuple", 
    "backport", 
    "dependency", 
    "g_clanCache", 
    "getSettings", 
    "getStrongholdEventEnabled", 
    "getStrongholdEventUrl", 
    "serverSettingsChangeListener", 
    "setSettings", 
    "showStrongholds", 
    "time_utils"
  ]
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ClansConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLAN_SUPPLY_ENABLED", 
    "CRAFT_MACHINE_URL", 
    "NOTIFICATION_ENABLED", 
    "NOTIFICATION_START_TIME", 
    "ON_ENTER_CLAN_BONUS", 
    "QUEST_URL", 
    "SECTION_NAME", 
    "STRONGHOLD_EVENT_BATTLE_MODE", 
    "STRONGHOLD_EVENT_ENABLED", 
    "STRONGHOLD_EVENT_URL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannerState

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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannerState", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer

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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.HANGAR_ALIASES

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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService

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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext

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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable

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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.SimpleNotifier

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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.SimpleNotifier", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner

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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.videosPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FIRST_BANNER_ENTERING_MADE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner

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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner._StrongholdEventBanner__getCurrentPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner._StrongholdEventBanner__getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner._StrongholdEventBanner__getTimeToNextAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner._StrongholdEventBanner__isEventActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner._StrongholdEventBanner__onDataFailed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner._StrongholdEventBanner__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner._StrongholdEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner", 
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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.showTimerBeforeEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBannerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBannerTooltip._onLoading

- Kind: method
- Signature: (self, state, startDate, endDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBannerTooltip", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "startDate", 
      "endDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/tooltips/stronghold_event_banner_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBannerTooltip"
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.Tuple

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
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.g_clanCache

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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.getSettings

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
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_helpers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.getStrongholdEventEnabled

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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.getStrongholdEventUrl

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

### gui.impl.lobby.stronghold_event.stronghold_event_banner.serverSettingsChangeListener

- Kind: function
- Signature: (*configKeys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3227, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.setSettings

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_helpers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.stronghold_event.stronghold_event_banner.showStrongholds

- Kind: function
- Signature: (url=, reloadView=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "url", 
      "reloadView"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 626, 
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

- gui.impl.lobby.stronghold_event.stronghold_event_banner.ClansConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannerState — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannerState._initialize (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer.events (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService.finalize (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService.getEntries (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService.getEntryData (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService.startListening (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService.updateEntries (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService.isAvailable (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable.addNotificator (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable.addNotificators (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable.clearNotification (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable.startNotification (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable.stopNotification (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.SimpleNotifier — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.title (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StandardEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBannerTooltip — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBannerTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBannerTooltip — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBannerTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner._StrongholdEventBanner__getCurrentPrimeTime (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner._StrongholdEventBanner__getState (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner._StrongholdEventBanner__getTimeToNextAction (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner._StrongholdEventBanner__isEventActive (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner._StrongholdEventBanner__onDataFailed (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner._StrongholdEventBanner__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner._StrongholdEventBanner__onUpdate (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.onAppear (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.onClick (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.onDisappear (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_METHOD → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.prepare (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.eventStartDate (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.isMode (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — DECLARES_PROPERTY → gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEventBanner — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.StrongholdEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_banner.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_banner — EXPOSES_RUNTIME_INSTANCE → gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.impl.lobby.stronghold_event.stronghold_event_banner — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.stronghold_event.stronghold_event_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.stronghold_event.stronghold_event_banner — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:18Z | runtime_introspection | Read-only REPL inventory: 134 symbols and 131 relationships.
