# gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:13Z
- Symbols: 173
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "ConfigKeys", 
    "DailyQuestMissionItem", 
    "DailyQuestProvider", 
    "IEventsCache", 
    "IHangarGuiController", 
    "IItemsCache", 
    "MissionItem", 
    "PREMIUM_TYPE", 
    "PremMissionsSortKey", 
    "PremiumDailyQuestMissionItem", 
    "PremiumQuestProvider", 
    "Quest", 
    "QuestProviderBase", 
    "WeeklyQuestMissionItem", 
    "WeeklyQuestProvider", 
    "WeightsModel", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "isDailyQuestsEnable", 
    "isPremiumQuestsEnable", 
    "isWeeklyQuestsEnable", 
    "logging", 
    "typing", 
    "umgConfigSchema"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS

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

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ConfigKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PREMIUM_DAILY", 
    "REGULAR_DAILY", 
    "WEEKLY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_TYPE", 
    "countdown", 
    "difficulty", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey", 
    "setItemType"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.countdown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getAnimationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getMissionPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.setItemType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ITEM", 
    "_KEY", 
    "_checkEnabled", 
    "destroy", 
    "getQuests", 
    "updateConfig"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider._checkEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache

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

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_isCompleted", 
    "_rawData", 
    "countdown", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey", 
    "isCompleted", 
    "itemId", 
    "itemType", 
    "rawData", 
    "secondaryKey", 
    "weight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.countdown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getAnimationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getMissionPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.isCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.rawData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "premMask"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 1496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremMissionsSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_cmp", 
    "item"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremMissionsSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremMissionsSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_TYPE", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getAnimationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getMissionPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_checkEnabled", 
    "_itemsCache", 
    "destroy", 
    "getQuests", 
    "updateConfig"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider._checkEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "_Quest__checkGroupedCompletion", 
    "_Quest__getVehicleStyleBonuses", 
    "_Quest__linkedActions", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_bonusDecorator", 
    "_checkConditions", 
    "_checkVehicleConditions", 
    "_children", 
    "_conditions", 
    "_data", 
    "_groupID", 
    "_id", 
    "_meta", 
    "_parents", 
    "_parentsName", 
    "_progress", 
    "accountReqs", 
    "bonusCond", 
    "eventsCache", 
    "getBonusCount", 
    "getBonuses", 
    "getChildren", 
    "getCompensation", 
    "getConditionsDescription", 
    "getGroupType", 
    "getParents", 
    "getParentsName", 
    "getProgressData", 
    "getProgressExpiryTime", 
    "getRawBonuses", 
    "getSuitableVehicles", 
    "getUserType", 
    "hasBonusType", 
    "hasPremIGRVehBonus", 
    "isAvailable", 
    "isCompensationPossible", 
    "isCompleted", 
    "isCompletedByGroup", 
    "itemsCache", 
    "linkedActions", 
    "lobbyContext", 
    "postBattleCond", 
    "postBattleInfo", 
    "preBattleCond", 
    "setChildren", 
    "setParents", 
    "setParentsName", 
    "shouldBeShown", 
    "showMissionAction", 
    "vehicleReqs"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._Quest__checkGroupedCompletion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "values", 
      "progress", 
      "bonusLimit", 
      "keyMaker"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._Quest__getVehicleStyleBonuses

- Kind: method
- Signature: (vehiclesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._bonusDecorator

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._checkConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._checkVehicleConditions

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getBonusCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupByKey", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "bonusName", 
      "isCompensation", 
      "bonusData", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getConditionsDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getGroupType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getParents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getParentsName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getProgressExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getRawBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getUserType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.hasBonusType

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.hasPremIGRVehBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isCompensationPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isCompletedByGroup

- Kind: method
- Signature: (self, groupByKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupByKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.linkedActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.postBattleInfo

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.setChildren

- Kind: method
- Signature: (self, children)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "children"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.setParents

- Kind: method
- Signature: (self, parents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parents"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.setParentsName

- Kind: method
- Signature: (self, parentsName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parentsName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.shouldBeShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.showMissionAction

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/event_items.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_QuestProviderBase__hangarGuiCtrl", 
    "_checkBonusCaps", 
    "_checkEnabled", 
    "_setCompletedState", 
    "_setPacker", 
    "_setRawData", 
    "destroy", 
    "getQuests", 
    "updateConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._checkBonusCaps

- Kind: method
- Signature: (self, bonusCaps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusCaps"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._checkEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._setCompletedState

- Kind: method
- Signature: (self, item, raw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "raw"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._setPacker

- Kind: method
- Signature: (self, item, packer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "packer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._setRawData

- Kind: method
- Signature: (self, item, raw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "raw"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_TYPE", 
    "_commonConditionId", 
    "_questId", 
    "_specialConditionIds", 
    "commonConditionId", 
    "getAnimationId", 
    "getBonusPacker", 
    "getMissionPacker", 
    "getRewardsSortKey", 
    "specialConditionIds"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.commonConditionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getAnimationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getMissionPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getRewardsSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/user_mission_item.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.specialConditionIds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem"
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ITEM", 
    "_KEY", 
    "_checkEnabled", 
    "_setConditions", 
    "destroy", 
    "getQuests", 
    "updateConfig"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider._checkEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider._setConditions

- Kind: method
- Signature: (self, item, raw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "raw"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/quest_providers.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_reprArgs", 
    "_weightByName", 
    "getWeightByName", 
    "weights"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/config_schemas/umg.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel.getWeightByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/config_schemas/umg.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers._logger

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

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.isDailyQuestsEnable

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

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.isPremiumQuestsEnable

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

### gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.isWeeklyQuestsEnable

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.ConfigKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.setItemType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem.countdown (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestMissionItem — INHERITS → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider._checkEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider.updateConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.DailyQuestProvider — INHERITS → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController.sfController (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.countdown (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.isCompleted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem.rawData (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.MissionItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremMissionsSortKey — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremMissionsSortKey._cmp (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremMissionsSortKey — INHERITS → gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumDailyQuestMissionItem — INHERITS → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider._checkEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider.updateConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.PremiumQuestProvider — INHERITS → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._checkBonusCaps (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._checkEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._setCompletedState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._setPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase._setRawData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase.updateConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._Quest__checkGroupedCompletion (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._Quest__getVehicleStyleBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._bonusDecorator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._checkConditions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest._checkVehicleConditions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getBonusCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getConditionsDescription (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getGroupType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getParents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getParentsName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getProgressData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getProgressExpiryTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getRawBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.getUserType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.hasBonusType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.hasPremIGRVehBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isCompensationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.isCompletedByGroup (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.postBattleInfo (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.setChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.setParents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.setParentsName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.shouldBeShown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.showMissionAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest.linkedActions (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.Quest — INHERITS → gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getAnimationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getMissionPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.commonConditionId (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem.specialConditionIds (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestMissionItem — INHERITS → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item.MissionItem (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider._checkEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider._setConditions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider.updateConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeeklyQuestProvider — INHERITS → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel._reprArgs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel.getWeightByName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.WeightsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:13Z | runtime_introspection | Read-only REPL inventory: 173 symbols and 170 relationships.
