# last_stand.gui.game_control.ls_global_chat_controller runtime API

- Module: last_stand.gui.game_control.ls_global_chat_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:33Z
- Symbols: 99
- Resources: 0

## Runtime symbols

### last_stand.gui.game_control.ls_global_chat_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AccountSettingsKeys", 
    "ChannelCarouselEvent", 
    "ChannelFindCriteria", 
    "Configs", 
    "EVENT_BUS_SCOPE", 
    "GUICommonEvent", 
    "IGlobalListener", 
    "ILSController", 
    "ILSGlobalChatController", 
    "ILobbyContext", 
    "LAZY_CHANNEL", 
    "LOG_ERROR", 
    "LSGlobalChatController", 
    "MESSENGER_VIEW_ALIAS", 
    "VIEW_SEARCH_CRITERIA", 
    "WindowLayer", 
    "_defCarouselItemCtx", 
    "absolute_import", 
    "channel_num_gen", 
    "channelsCtrlProperty", 
    "dependency", 
    "g_eventBus", 
    "getViewName", 
    "gui", 
    "ls_account_settings", 
    "sf_lobby", 
    "showLazyChannelWindow"
  ]
}

### last_stand.gui.game_control.ls_global_chat_controller.AccountSettingsKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.game_control.ls_global_chat_controller.ChannelCarouselEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLOSE_ALL_EXCEPT_CURRENT", 
    "CLOSE_BUTTON_CLICK", 
    "MINIMIZE_ALL_CHANNELS", 
    "ON_WINDOW_CHANGE_FOCUS", 
    "ON_WINDOW_CHANGE_OPEN_STATE", 
    "OPEN_BUTTON_CLICK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### last_stand.gui.game_control.ls_global_chat_controller.ChannelFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "find"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.ExternalCriteria"
  ]
}

### last_stand.gui.game_control.ls_global_chat_controller.ChannelFindCriteria.find

- Kind: method
- Signature: (self, name, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ChannelFindCriteria", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "obj"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/ChannelsCarouselHandler.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.game_control.ls_global_chat_controller.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### last_stand.gui.game_control.ls_global_chat_controller.GUICommonEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LOBBY_VIEW_LOADED", 
    "LOBBY_VIEW_LOADING"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController"
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSGlobalChatController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isEnabled"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.game_control.ls_global_chat_controller.ILSGlobalChatController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILSGlobalChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_global_chat_controller.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext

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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext"
}

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext"
}

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext", 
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

### last_stand.gui.game_control.ls_global_chat_controller.LAZY_CHANNEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND_GLOBAL_CHANNEL", 
    "LAST_STAND_GLOBAL_CHANNEL_EASY", 
    "LAST_STAND_GLOBAL_CHANNEL_HARD", 
    "LAST_STAND_GLOBAL_CHANNEL_MEDIUM", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.LAZY_CHANNEL", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.game_control.ls_global_chat_controller.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "SYS_CHANNELS_PARAM_KEY", 
    "_LSGlobalChatController__clear", 
    "_LSGlobalChatController__handlerMinimizeAll", 
    "_onServerSettingChanged", 
    "_update", 
    "addChannel", 
    "app", 
    "channelsCtrl", 
    "fini", 
    "isAllChatsDisabled", 
    "isChatEnabled", 
    "isEnabled", 
    "lobbyContext", 
    "lsCtrl", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "removeChannel"
  ], 
  "bases": [
    "last_stand.skeletons.ls_global_chat_controller.ILSGlobalChatController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController._LSGlobalChatController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_global_chat_controller.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController._LSGlobalChatController__handlerMinimizeAll

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_global_chat_controller.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController._onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_global_chat_controller.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_global_chat_controller.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.addChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_global_chat_controller.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController"
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.channelsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController"
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_global_chat_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.isAllChatsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_global_chat_controller.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.isChatEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_global_chat_controller.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_global_chat_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_global_chat_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_global_chat_controller.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_global_chat_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_global_chat_controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.removeChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/game_control/ls_global_chat_controller.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.MESSENGER_VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### last_stand.gui.game_control.ls_global_chat_controller.VIEW_SEARCH_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "VIEW_ALIAS", 
    "VIEW_UNIQUE_NAME"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.game_control.ls_global_chat_controller.VIEW_SEARCH_CRITERIA.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_global_chat_controller.VIEW_SEARCH_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/containers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.game_control.ls_global_chat_controller._defCarouselItemCtx

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "label", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "canClose", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "isNotified", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "icon", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "order", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "criteria", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "layer", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "openHandler", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "readyData", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "tooltipData", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher._CarouselItemCtx"
}

### last_stand.gui.game_control.ls_global_chat_controller.channelsCtrlProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### last_stand.gui.game_control.ls_global_chat_controller.getViewName

- Kind: function
- Signature: (viewAlias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "viewAlias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.game_control.ls_global_chat_controller.sf_lobby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

### last_stand.gui.game_control.ls_global_chat_controller.showLazyChannelWindow

- Kind: function
- Signature: (clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/events_dispatcher.py", 
    "first_line": 22, 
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

- last_stand.gui.game_control.ls_global_chat_controller.AccountSettingsKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.ChannelCarouselEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.ChannelFindCriteria — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ChannelFindCriteria.find (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ChannelFindCriteria — INHERITS → gui.Scaleform.framework.managers.containers.ExternalCriteria (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.GUICommonEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — DECLARES_PROPERTY → last_stand.gui.game_control.ls_global_chat_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.ls_global_chat_controller.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.ILSGlobalChatController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILSGlobalChatController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILSGlobalChatController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.update (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_PROPERTY → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — DECLARES_PROPERTY → last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- last_stand.gui.game_control.ls_global_chat_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.LAZY_CHANNEL — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.LAZY_CHANNEL — INHERITS → messenger.m_constants.LAZY_CHANNEL (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController._LSGlobalChatController__clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController._LSGlobalChatController__handlerMinimizeAll (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController._onServerSettingChanged (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController._update (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.addChannel (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.isAllChatsDisabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.isChatEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.onLobbyInited (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.removeChannel (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_PROPERTY → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.app (Runtime property descriptor)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — DECLARES_PROPERTY → last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController.channelsCtrl (Runtime property descriptor)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.LSGlobalChatController — INHERITS → last_stand.skeletons.ls_global_chat_controller.ILSGlobalChatController (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.MESSENGER_VIEW_ALIAS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.VIEW_SEARCH_CRITERIA — DECLARES_METHOD → last_stand.gui.game_control.ls_global_chat_controller.VIEW_SEARCH_CRITERIA.ALL (Runtime class dictionary)
- last_stand.gui.game_control.ls_global_chat_controller.VIEW_SEARCH_CRITERIA — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.channelsCtrlProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller.sf_lobby — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- last_stand.gui.game_control.ls_global_chat_controller — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher._CarouselItemCtx (Instance found in module global namespace)
- last_stand.gui.game_control.ls_global_chat_controller — IMPORTS → gui (Runtime module namespace reference)
- last_stand.gui.game_control.ls_global_chat_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.game_control.ls_global_chat_controller — IMPORTS → last_stand.gui.ls_account_settings (Runtime module namespace reference)
- last_stand.gui.game_control.ls_global_chat_controller — IMPORTS → messenger.ext.channel_num_gen (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:33Z | runtime_introspection | Read-only REPL inventory: 99 symbols and 105 relationships.
