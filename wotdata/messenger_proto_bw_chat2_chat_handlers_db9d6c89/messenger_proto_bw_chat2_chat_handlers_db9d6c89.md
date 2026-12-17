# messenger.proto.bw_chat2.chat_handlers runtime API

- Module: messenger.proto.bw_chat2.chat_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:36Z
- Symbols: 272
- Resources: 0

## Runtime symbols

### messenger.proto.bw_chat2.chat_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AdminChatCommandHandler", 
    "AntispamHandler", 
    "ArenaChatHandler", 
    "BATTLE_CHANNEL", 
    "BATTLE_CHAT_COMMANDS", 
    "BONUS_CAPS", 
    "BattleChatCmdGameModeCoolDownData", 
    "BattleChatCommandHandler", 
    "BattleCommandFactory", 
    "BattleReplay", 
    "BigWorld", 
    "CallbackDelayer", 
    "ChannelsStorage", 
    "DEFAULT_SPAM_PROTECTION_SETTING", 
    "GUI_SETTINGS", 
    "IBattleCommandFactory", 
    "IBattleCommunicationsSettings", 
    "IBattleSessionProvider", 
    "INVALID_VEHICLE_POSITION", 
    "MESSENGER_SCOPE", 
    "MessengerStorageDescriptor", 
    "PREBATTLE_TYPE", 
    "UNIT_CHAT_COMMANDS", 
    "USER_TAG", 
    "UnitChatHandler", 
    "UnitCommandFactory", 
    "UserEntityScope", 
    "UsersStorage", 
    "WeakMethodProxy", 
    "_ACTIONS", 
    "_ActionsCollection", 
    "_EPIC_MINIMAP_ZOOM_MODE_SCALE", 
    "_EntityChatHandler", 
    "_LIMITS", 
    "_MUTE_CHAT_COMMAND_AND_SENDER_DURATION", 
    "_logger", 
    "absolute_import", 
    "admin_chat_cmd", 
    "bw2_provider", 
    "dependency", 
    "deque", 
    "entities", 
    "errors", 
    "g_messengerEvents", 
    "g_mutedMessages", 
    "getCoolDownConfig", 
    "limits", 
    "logging", 
    "namedtuple", 
    "operator", 
    "weakref", 
    "wrappers"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_onResponseFailure", 
    "_onResponseSuccess", 
    "parseLine", 
    "send"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.provider.ResponseDictHandler"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler._onResponseFailure

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ids", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler._onResponseSuccess

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ids", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler.parseLine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "text", 
      "clientID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler.send

- Kind: method
- Signature: (self, decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "decorator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.AntispamHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_AntispamHandler__COMMAND_PER_TICK", 
    "_AntispamHandler__SEND_COMMAND_TICK_DELAY", 
    "_AntispamHandler__TICK_DELAY", 
    "_AntispamHandler__antispamTick", 
    "_AntispamHandler__counterTick", 
    "start", 
    "stopAndClear", 
    "validate"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.AntispamHandler._AntispamHandler__antispamTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.AntispamHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.AntispamHandler._AntispamHandler__counterTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.AntispamHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 936, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.AntispamHandler.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.AntispamHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.AntispamHandler.stopAndClear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.AntispamHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.AntispamHandler.validate

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.AntispamHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ArenaChatHandler__doRemoveChannels", 
    "_ArenaChatHandler__sessionProvider", 
    "_doInit", 
    "_getChannel", 
    "_getClientIDForCommand", 
    "_getUser", 
    "_preprocessMessageVO", 
    "clear", 
    "getCommonChannel", 
    "getTeamChannel", 
    "leave"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler._ArenaChatHandler__doRemoveChannels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler._doInit

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler._getChannel

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler._getClientIDForCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler._getUser

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler._preprocessMessageVO

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler.getCommonChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler.getTeamChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BATTLE_CHANNEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "NAMES", 
    "REQUIRED", 
    "SQUAD", 
    "TEAM", 
    "_ITEM", 
    "isInitialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.BATTLE_CHANNEL.isInitialized

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BATTLE_CHANNEL", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 193, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

### messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleChatCmdGameModeCoolDownData(teamChatCmdCooldown, sameChatCmdCooldown, sameTargetChatCmdCooldown, otherChatCmdCooldown, attentionToTeamLimit, attentionToTimeframeLimit, timeframeToAttentionCmds)

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attentionToTeamLimit", 
    "attentionToTimeframeLimit", 
    "otherChatCmdCooldown", 
    "sameChatCmdCooldown", 
    "sameTargetChatCmdCooldown", 
    "teamChatCmdCooldown", 
    "timeframeToAttentionCmds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleChatCmdGameModeCoolDownData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleChatCmdGameModeCoolDownData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData.attentionToTeamLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData"
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData.attentionToTimeframeLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData"
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData.otherChatCmdCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData"
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData.sameChatCmdCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData"
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData.sameTargetChatCmdCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData"
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData.teamChatCmdCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData"
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData.timeframeToAttentionCmds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData"
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_BattleChatCommandHandler__isSilentMode", 
    "_BattleChatCommandHandler__isSilentModeForEpicBattleMode", 
    "_BattleChatCommandHandler__onBattleCommunicationSettingsChanged", 
    "_BattleChatCommandHandler__onCommandReceived", 
    "_BattleChatCommandHandler__onVehicleKilled", 
    "_BattleChatCommandHandler__processCommand", 
    "_BattleChatCommandHandler__sessionProvider", 
    "_BattleChatCommandHandler__startAntispamHandler", 
    "_onResponseFailure", 
    "battleCommunications", 
    "clear", 
    "create4Reload", 
    "createByBaseIndexAndName", 
    "createByGlobalMsgName", 
    "createByName", 
    "createByNameTarget", 
    "createByObjectiveIndex", 
    "createByPosition", 
    "createCancelReplyByName", 
    "createClearChatCommandsFromTarget", 
    "createReplyByName", 
    "createSPGAimTargetCommand", 
    "factory", 
    "goToReplay", 
    "registerHandlers", 
    "send", 
    "switch", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.provider.ResponseDictHandler", 
    "messenger.proto.interfaces.IBattleCommandFactory"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._BattleChatCommandHandler__isSilentMode

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._BattleChatCommandHandler__isSilentModeForEpicBattleMode

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._BattleChatCommandHandler__onBattleCommunicationSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._BattleChatCommandHandler__onCommandReceived

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ids", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._BattleChatCommandHandler__onVehicleKilled

- Kind: method
- Signature: (self, victimID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "victimID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 827, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._BattleChatCommandHandler__processCommand

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._BattleChatCommandHandler__startAntispamHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._onResponseFailure

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ids", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.create4Reload

- Kind: method
- Signature: (self, isCassetteClip, timeLeft, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isCassetteClip", 
      "timeLeft", 
      "quantity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createByBaseIndexAndName

- Kind: method
- Signature: (self, pointID, commandName, baseName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pointID", 
      "commandName", 
      "baseName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createByGlobalMsgName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "baseName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createByNameTarget

- Kind: method
- Signature: (self, name, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createByObjectiveIndex

- Kind: method
- Signature: (self, idx, isAtk, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "isAtk", 
      "actionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createByPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "name", 
      "reloadTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createCancelReplyByName

- Kind: method
- Signature: (self, replyID, replyType, replierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "replyID", 
      "replyType", 
      "replierID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createClearChatCommandsFromTarget

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "targetMarkerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createReplyByName

- Kind: method
- Signature: (self, replyID, replyType, replierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "replyID", 
      "replyType", 
      "replierID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createSPGAimTargetCommand

- Kind: method
- Signature: (self, targetID, reloadTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "reloadTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.factory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler"
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.goToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.send

- Kind: method
- Signature: (self, decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "decorator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "create4Reload", 
    "createByAction", 
    "createByBaseIndexAndName", 
    "createByGlobalMsgName", 
    "createByName", 
    "createByNameTarget", 
    "createByObjectiveIndex", 
    "createByPosition", 
    "createCancelReplyByName", 
    "createClearChatCommandsFromTarget", 
    "createReplyByName", 
    "createSPGAimTargetCommand", 
    "getEnemyTargetCommandsIDs"
  ], 
  "bases": [
    "messenger.proto.interfaces.IBattleCommandFactory"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.create4Reload

- Kind: method
- Signature: (self, isCassetteClip, timeLeft, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isCassetteClip", 
      "timeLeft", 
      "quantity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createByAction

- Kind: method
- Signature: (actionID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createByBaseIndexAndName

- Kind: method
- Signature: (self, pointID, commandName, baseName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pointID", 
      "commandName", 
      "baseName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createByGlobalMsgName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "baseName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createByNameTarget

- Kind: method
- Signature: (self, name, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createByObjectiveIndex

- Kind: method
- Signature: (self, idx, isAtk, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "isAtk", 
      "actionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createByPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "name", 
      "reloadTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createCancelReplyByName

- Kind: method
- Signature: (self, replyID, replyType, replierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "replyID", 
      "replyType", 
      "replierID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createClearChatCommandsFromTarget

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "targetMarkerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createReplyByName

- Kind: method
- Signature: (self, replyID, replyType, replierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "replyID", 
      "replyType", 
      "replierID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createSPGAimTargetCommand

- Kind: method
- Signature: (self, targetID, reloadTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "reloadTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.getEnemyTargetCommandsIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.chat_handlers.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.chat_handlers.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ChannelsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChannelsStorage__channels", 
    "_getCachedData", 
    "_setCachedData", 
    "addChannel", 
    "all", 
    "clear", 
    "getChannel", 
    "getChannelByCriteria", 
    "getChannelsByCriteria", 
    "removeChannel"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.ChannelsStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ChannelsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ChannelsStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ChannelsStorage.addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ChannelsStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ChannelsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ChannelsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ChannelsStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ChannelsStorage.getChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ChannelsStorage.getChannelByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ChannelsStorage.getChannelsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ChannelsStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.ChannelsStorage.removeChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.ChannelsStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channel", 
      "clear"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/ChannelsStorage.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.DEFAULT_SPAM_PROTECTION_SETTING

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "teamChatCmdCooldown", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "sameChatCmdCooldown", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "sameTargetChatCmdCooldown", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "otherChatCmdCooldown", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "attentionToTeamLimit", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "attentionToTimeframeLimit", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "timeframeToAttentionCmds", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

### messenger.proto.bw_chat2.chat_handlers.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "create4Reload", 
    "createByBaseIndexAndName", 
    "createByName", 
    "createByNameTarget", 
    "createByObjectiveIndex", 
    "createByPosition", 
    "createCancelReplyByName", 
    "createClearChatCommandsFromTarget", 
    "createReplyByName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.create4Reload

- Kind: method
- Signature: (self, isCassetteClip, timeLeft, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isCassetteClip", 
      "timeLeft", 
      "quantity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createByBaseIndexAndName

- Kind: method
- Signature: (self, pointID, commandName, baseName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pointID", 
      "commandName", 
      "baseName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createByNameTarget

- Kind: method
- Signature: (self, name, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createByObjectiveIndex

- Kind: method
- Signature: (self, idx, isAtk, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "isAtk", 
      "actionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createByPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "name", 
      "reloadTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createCancelReplyByName

- Kind: method
- Signature: (self, replyID, replyType, replierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "replyID", 
      "replyType", 
      "replierID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createClearChatCommandsFromTarget

- Kind: method
- Signature: (self, targetID, targetMarkerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "targetMarkerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createReplyByName

- Kind: method
- Signature: (self, replyID, replyType, replierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "replyID", 
      "replyType", 
      "replierID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings"
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.showBaseMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings"
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.showCalloutMessages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings"
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings"
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.showInPlayerList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings"
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.showLocationMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings"
}

### messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.showStickyMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings"
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider"
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.MESSENGER_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.MessengerStorageDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### messenger.proto.bw_chat2.chat_handlers.USER_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_UnitChatHandler__doCreateChannel", 
    "_UnitChatHandler__doRemoveChannel", 
    "_UnitChatHandler__onCommandReceived", 
    "_UnitChatHandler__sessionProvider", 
    "_addHistory", 
    "_doInit", 
    "_getChannel", 
    "_getClientIDForCommand", 
    "_getUser", 
    "_onMessageBroadcast", 
    "_preprocessMessageVO", 
    "addHistory", 
    "clear", 
    "createByMapPos", 
    "getUnitChannel", 
    "leave", 
    "registerHandlers", 
    "send", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._UnitChatHandler__doCreateChannel

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._UnitChatHandler__doRemoveChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._UnitChatHandler__onCommandReceived

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ids", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._addHistory

- Kind: method
- Signature: (self, iterator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._doInit

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._getChannel

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._getClientIDForCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._getUser

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._onMessageBroadcast

- Kind: method
- Signature: (self, _, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._preprocessMessageVO

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.addHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.createByMapPos

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.getUnitChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.send

- Kind: method
- Signature: (self, decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "decorator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitCommandFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "createByAction", 
    "createByMapPos"
  ], 
  "bases": [
    "messenger.proto.interfaces.IUnitCommandFactory"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.UnitCommandFactory.createByAction

- Kind: method
- Signature: (actionID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitCommandFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "actionID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/unit_chat_cmd.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UnitCommandFactory.createByMapPos

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UnitCommandFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/unit_chat_cmd.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UserEntityScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "exclude", 
      "include"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exCurrent"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "includeEmpty"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "protoType", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tags", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "category", 
      "name", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.chat_handlers._ACTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

### messenger.proto.bw_chat2.chat_handlers._ACTIONS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._ACTIONS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._ACTIONS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._ACTIONS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._ACTIONS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._ACTIONS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._ACTIONS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._ACTIONS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._ActionsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ActionsCollection(initID, deInitID, onBroadcastID, broadcastID)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "broadcastID", 
    "deInitID", 
    "initID", 
    "onBroadcastID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.proto.bw_chat2.chat_handlers._ActionsCollection._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._ActionsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._ActionsCollection._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ActionsCollection object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._ActionsCollection", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._ActionsCollection._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ActionsCollection object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._ActionsCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.proto.bw_chat2.chat_handlers._ActionsCollection.broadcastID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._ActionsCollection"
}

### messenger.proto.bw_chat2.chat_handlers._ActionsCollection.deInitID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._ActionsCollection"
}

### messenger.proto.bw_chat2.chat_handlers._ActionsCollection.initID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._ActionsCollection"
}

### messenger.proto.bw_chat2.chat_handlers._ActionsCollection.onBroadcastID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._ActionsCollection"
}

### messenger.proto.bw_chat2.chat_handlers._EPIC_MINIMAP_ZOOM_MODE_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_EntityChatHandler__me_onUsersListReceived", 
    "_addChannel", 
    "_addHistory", 
    "_addMessage", 
    "_doInit", 
    "_getChannel", 
    "_getClientIDForCommand", 
    "_getUser", 
    "_onEntityChatDeInit", 
    "_onEntityChatInit", 
    "_onMessageBroadcast", 
    "_onResponseFailure", 
    "_preprocessMessage", 
    "_preprocessMessageVO", 
    "_removeChannel", 
    "addHistory", 
    "broadcast", 
    "channelsStorage", 
    "clear", 
    "disconnect", 
    "isBroadcastInCooldown", 
    "isInited", 
    "leave", 
    "registerHandlers", 
    "unregisterHandlers", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.provider.ResponseSeqHandler"
  ]
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._EntityChatHandler__me_onUsersListReceived

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._addChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._addHistory

- Kind: method
- Signature: (self, iterator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._addMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._doInit

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._getChannel

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._getClientIDForCommand

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._getUser

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._onEntityChatDeInit

- Kind: method
- Signature: (self, _, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._onEntityChatInit

- Kind: method
- Signature: (self, _, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._onMessageBroadcast

- Kind: method
- Signature: (self, _, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._onResponseFailure

- Kind: method
- Signature: (self, ids, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ids", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._preprocessMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._preprocessMessageVO

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._removeChannel

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.addHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.broadcast

- Kind: method
- Signature: (self, text, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.isBroadcastInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.registerHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.unregisterHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.bw_chat2.chat_handlers._EntityChatHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers._LIMITS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ADMIN_COMMANDS_FROM_CLIENT_COOLDOWN_SEC", 
    "BATTLE_CHANNEL_MESSAGE_MAX_SIZE", 
    "BATTLE_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "BROADCASTS_FROM_CLIENT_COOLDOWN_SEC", 
    "FIND_USERS_BY_NAME_MAX_RESULT_SIZE", 
    "FIND_USERS_BY_NAME_REQUEST_COOLDOWN_SEC", 
    "UNIT_CHANNEL_MESSAGE_MAX_SIZE", 
    "UNIT_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "VOIP_CREDENTIALS_REQUEST_COOLDOWN_SEC"
  ], 
  "bases": []
}

### messenger.proto.bw_chat2.chat_handlers._MUTE_CHAT_COMMAND_AND_SENDER_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.proto.bw_chat2.chat_handlers._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### messenger.proto.bw_chat2.chat_handlers.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.bw_chat2.chat_handlers.getCoolDownConfig

- Kind: function
- Signature: (bonusChecker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusChecker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/bw_chat2/chat_handlers.py", 
    "first_line": 949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.bw_chat2.chat_handlers.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler._onResponseFailure (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler._onResponseSuccess (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler.parseLine (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler.send (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.AdminChatCommandHandler — INHERITS → messenger.proto.bw_chat2.provider.ResponseDictHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.AntispamHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.AntispamHandler._AntispamHandler__antispamTick (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.AntispamHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.AntispamHandler._AntispamHandler__counterTick (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.AntispamHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.AntispamHandler.start (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.AntispamHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.AntispamHandler.stopAndClear (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.AntispamHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.AntispamHandler.validate (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.AntispamHandler — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler._ArenaChatHandler__doRemoveChannels (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler._doInit (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler._getChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler._getClientIDForCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler._getUser (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler._preprocessMessageVO (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler.getCommonChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler.getTeamChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler.leave (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ArenaChatHandler — INHERITS → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.BATTLE_CHANNEL — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BATTLE_CHANNEL.isInitialized (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BATTLE_CHANNEL — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS.check (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS.checkAll (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS.checkAny (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS.get (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BONUS_CAPS.init (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData._asdict (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData._make (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData._replace (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData.attentionToTeamLimit (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData.attentionToTimeframeLimit (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData.otherChatCmdCooldown (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData.sameChatCmdCooldown (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData.sameTargetChatCmdCooldown (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData.teamChatCmdCooldown (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData.timeframeToAttentionCmds (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCmdGameModeCoolDownData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._BattleChatCommandHandler__isSilentMode (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._BattleChatCommandHandler__isSilentModeForEpicBattleMode (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._BattleChatCommandHandler__onBattleCommunicationSettingsChanged (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._BattleChatCommandHandler__onCommandReceived (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._BattleChatCommandHandler__onVehicleKilled (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._BattleChatCommandHandler__processCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._BattleChatCommandHandler__startAntispamHandler (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler._onResponseFailure (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.create4Reload (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createByBaseIndexAndName (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createByGlobalMsgName (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createByName (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createByNameTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createByObjectiveIndex (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createByPosition (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createCancelReplyByName (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createClearChatCommandsFromTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createReplyByName (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.createSPGAimTargetCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.goToReplay (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.send (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.switch (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler.factory (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — INHERITS → messenger.proto.bw_chat2.provider.ResponseDictHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.BattleChatCommandHandler — INHERITS → messenger.proto.interfaces.IBattleCommandFactory (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.create4Reload (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createByAction (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createByBaseIndexAndName (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createByGlobalMsgName (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createByName (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createByNameTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createByObjectiveIndex (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createByPosition (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createCancelReplyByName (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createClearChatCommandsFromTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createReplyByName (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.createSPGAimTargetCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory.getEnemyTargetCommandsIDs (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.BattleCommandFactory — INHERITS → messenger.proto.interfaces.IBattleCommandFactory (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.CallbackDelayer — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.CallbackDelayer — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.CallbackDelayer — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.CallbackDelayer.delayCallback (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.CallbackDelayer — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.CallbackDelayer.destroy (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.CallbackDelayer — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.CallbackDelayer — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.CallbackDelayer.stopCallback (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ChannelsStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ChannelsStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ChannelsStorage.addChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ChannelsStorage.all (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ChannelsStorage.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ChannelsStorage.getChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ChannelsStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.ChannelsStorage.removeChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.ChannelsStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.create4Reload (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createByBaseIndexAndName (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createByName (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createByNameTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createByObjectiveIndex (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createByPosition (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createCancelReplyByName (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createClearChatCommandsFromTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory.createReplyByName (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommandFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.init (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.IBattleCommunicationsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.exit (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.getCtx (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.start (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.stop (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.battleCache (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.dynamic (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.invitations (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider.shared (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.MESSENGER_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.MessengerStorageDescriptor — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.USER_TAG — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.USER_TAG — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.USER_TAG — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.USER_TAG — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._UnitChatHandler__doCreateChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._UnitChatHandler__doRemoveChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._UnitChatHandler__onCommandReceived (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._addHistory (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._doInit (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._getChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._getClientIDForCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._getUser (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._onMessageBroadcast (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler._preprocessMessageVO (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.addHistory (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.createByMapPos (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.getUnitChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.leave (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.send (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitChatHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitChatHandler — INHERITS → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.UnitCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitCommandFactory.createByAction (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitCommandFactory — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UnitCommandFactory.createByMapPos (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UnitCommandFactory — INHERITS → messenger.proto.interfaces.IUnitCommandFactory (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.UserEntityScope — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.all (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._ACTIONS.getActionName (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._ACTIONS.isBattleChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._ACTIONS.isUnitChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._ACTIONS — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._ActionsCollection — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._ActionsCollection._asdict (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._ActionsCollection — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._ActionsCollection._make (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._ActionsCollection — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._ActionsCollection._replace (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._ActionsCollection — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers._ActionsCollection.broadcastID (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers._ActionsCollection — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers._ActionsCollection.deInitID (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers._ActionsCollection — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers._ActionsCollection.initID (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers._ActionsCollection — DECLARES_PROPERTY → messenger.proto.bw_chat2.chat_handlers._ActionsCollection.onBroadcastID (Runtime property descriptor)
- messenger.proto.bw_chat2.chat_handlers._ActionsCollection — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._EntityChatHandler__me_onUsersListReceived (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._addChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._addHistory (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._addMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._doInit (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._getChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._getClientIDForCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._getUser (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._onEntityChatDeInit (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._onEntityChatInit (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._onMessageBroadcast (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._onResponseFailure (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._preprocessMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._preprocessMessageVO (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler._removeChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.addHistory (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.broadcast (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.disconnect (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.isBroadcastInCooldown (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.isInited (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.leave (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — DECLARES_METHOD → messenger.proto.bw_chat2.chat_handlers._EntityChatHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.chat_handlers._EntityChatHandler — INHERITS → messenger.proto.bw_chat2.provider.ResponseSeqHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.chat_handlers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- messenger.proto.bw_chat2.chat_handlers — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- messenger.proto.bw_chat2.chat_handlers — EXPOSES_RUNTIME_INSTANCE → messenger_common_chat2.BattleChatCmdGameModeCoolDownData (Instance found in module global namespace)
- messenger.proto.bw_chat2.chat_handlers — IMPORTS → BattleReplay (Runtime module namespace reference)
- messenger.proto.bw_chat2.chat_handlers — IMPORTS → BigWorld (Runtime module namespace reference)
- messenger.proto.bw_chat2.chat_handlers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.proto.bw_chat2.chat_handlers — IMPORTS → logging (Runtime module namespace reference)
- messenger.proto.bw_chat2.chat_handlers — IMPORTS → messenger.proto.bw_chat2.admin_chat_cmd (Runtime module namespace reference)
- messenger.proto.bw_chat2.chat_handlers — IMPORTS → messenger.proto.bw_chat2.entities (Runtime module namespace reference)
- messenger.proto.bw_chat2.chat_handlers — IMPORTS → messenger.proto.bw_chat2.errors (Runtime module namespace reference)
- messenger.proto.bw_chat2.chat_handlers — IMPORTS → messenger.proto.bw_chat2.limits (Runtime module namespace reference)
- messenger.proto.bw_chat2.chat_handlers — IMPORTS → messenger.proto.bw_chat2.provider (Runtime module namespace reference)
- messenger.proto.bw_chat2.chat_handlers — IMPORTS → messenger.proto.bw_chat2.wrappers (Runtime module namespace reference)
- messenger.proto.bw_chat2.chat_handlers — IMPORTS → operator (Runtime module namespace reference)
- messenger.proto.bw_chat2.chat_handlers — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:36Z | runtime_introspection | Read-only REPL inventory: 272 symbols and 275 relationships.
