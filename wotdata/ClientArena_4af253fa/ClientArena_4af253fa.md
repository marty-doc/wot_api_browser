# ClientArena runtime API

- Module: ClientArena
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:23Z
- Symbols: 152
- Resources: 0

## Runtime symbols

### ClientArena

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "ARENA_UPDATE", 
    "ASPECT", 
    "ATTACK_REASON", 
    "ArenaType", 
    "AsyncEvent", 
    "AsyncScope", 
    "BONUS_CAPS", 
    "BattleModifiers", 
    "BigWorld", 
    "BrokenPromiseError", 
    "CallableProviderType", 
    "ClientArena", 
    "CollisionResult", 
    "Dict", 
    "EXT_DATA_MODIFIERS_KEY", 
    "EXT_DATA_PROGRESSION_KEY", 
    "EXT_DATA_SLOT_KEY", 
    "Event", 
    "Math", 
    "Plane", 
    "TeamBaseProvider", 
    "_ArenaVehiclesAwaiter", 
    "_BBCollider", 
    "_convertToList", 
    "_logger", 
    "absolute_import", 
    "arenaVScriptsConfig", 
    "assembler", 
    "defaultdict", 
    "division", 
    "g_playerEvents", 
    "logging", 
    "makeMultiPlanProvider", 
    "namedtuple", 
    "pickle", 
    "preprocessBotName", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "wg_async", 
    "wg_await", 
    "zlib"
  ]
}

### ClientArena.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### ClientArena.ARENA_UPDATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AVATAR_READY", 
    "BASE_CAPTURED", 
    "BASE_POINTS", 
    "COMBAT_EQUIPMENT_USED", 
    "FLAG_STATE_CHANGED", 
    "FLAG_TEAMS", 
    "FOG_OF_WAR", 
    "INTERACTIVE_STATS", 
    "OWN_VEHICLE_INSIDE_RP", 
    "OWN_VEHICLE_LOCKED_FOR_RP", 
    "PERIOD", 
    "RADAR_INFO_RECEIVED", 
    "RESOURCE_POINT_STATE_CHANGED", 
    "SETTINGS", 
    "STATISTICS", 
    "SYNC_OBJECTS", 
    "SYNC_OBJECTS_DIFF", 
    "TEAM_KILLER", 
    "VEHICLE_ADDED", 
    "VEHICLE_DESCR", 
    "VEHICLE_KILLED", 
    "VEHICLE_LIST", 
    "VEHICLE_RECOVERED", 
    "VEHICLE_STATISTICS", 
    "VEHICLE_UPDATED", 
    "VIEW_POINTS"
  ], 
  "bases": []
}

### ClientArena.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientArena.ATTACK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "ADAPTATION_HEALTH_RESTORE", 
    "ARTILLERY_EQ", 
    "ARTILLERY_PROTECTION", 
    "ARTILLERY_SECTOR", 
    "BASE_DEFENDER_BONUS", 
    "BATTLESHIP", 
    "BERSERKER", 
    "BLIZZARD_ABILITY", 
    "BOMBERS", 
    "BOMBER_EQ", 
    "BRANDER_RAM", 
    "BUNKER_DESTROYED", 
    "CGF_WORLD", 
    "CLING_BRANDER", 
    "CLING_BRANDER_RAM", 
    "CORRODING_SHOT", 
    "DAMAGE_ZONE", 
    "DART", 
    "DEATH_ZONE", 
    "DESTROYER", 
    "DROWNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FORT_ARTILLERY_EQ", 
    "GAS_ATTACK", 
    "HE_ROCKET", 
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "MANUAL", 
    "MINEFIELD_EQ", 
    "MINEFIELD_ZONE", 
    "MISSILE_DAMAGE", 
    "NONE", 
    "OVERHEAT_EXECUTE", 
    "OVERTURN", 
    "RAGE", 
    "RAM", 
    "RECOVERY", 
    "REDIRECTED_DAMAGE", 
    "SHOT", 
    "SLAVE_BOT_DAMAGED", 
    "SMOKE", 
    "SNOWSTORM", 
    "SONAR_ABILITY", 
    "SPAWNED_BOT_EXPLOSION", 
    "STATIC_DEATH_ZONE", 
    "THUNDER_STRIKE", 
    "ULTIMATE", 
    "VEHICLE_EXPLOSION", 
    "WORLD_COLLISION", 
    "getIndex", 
    "getValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientArena.ATTACK_REASON.getIndex

- Kind: method
- Signature: (cls, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ATTACK_REASON"
}

### ClientArena.ATTACK_REASON.getValue

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ATTACK_REASON"
}

### ClientArena.AsyncEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### ClientArena.AsyncEvent._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.AsyncEvent"
}

### ClientArena.AsyncEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.AsyncEvent"
}

### ClientArena.AsyncEvent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.AsyncEvent"
}

### ClientArena.AsyncEvent.is_set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.AsyncEvent"
}

### ClientArena.AsyncEvent.set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.AsyncEvent"
}

### ClientArena.AsyncEvent.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.AsyncEvent"
}

### ClientArena.AsyncScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "registerObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientArena.AsyncScope.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.AsyncScope"
}

### ClientArena.AsyncScope.registerObject

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.AsyncScope"
}

### ClientArena.BONUS_CAPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 195, 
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

### ClientArena.BONUS_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BONUS_CAPS"
}

### ClientArena.BONUS_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BONUS_CAPS"
}

### ClientArena.BONUS_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BONUS_CAPS"
}

### ClientArena.BONUS_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BONUS_CAPS"
}

### ClientArena.BONUS_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BONUS_CAPS"
}

### ClientArena.BattleModifiers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

### ClientArena.BattleModifiers._BattleModifiers__makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers._initFromConfig

- Kind: method
- Signature: (self, config, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers.clearConstantsModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers.clearVehicleModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers.descr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers.domain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers.get

- Kind: method
- Signature: (self, paramId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers.getConstantsModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers.getConstantsOriginal

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers.getVehicleModification

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers.getVsePlansByAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers.haveDomain

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers.haveScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers.retrieveDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BattleModifiers.scope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.BattleModifiers"
}

### ClientArena.BrokenPromiseError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### ClientArena.CallableProviderType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ARENA", 
    "DEATH_ZONES", 
    "ENTITY", 
    "HANGAR", 
    "LOOT"
  ], 
  "bases": []
}

### ClientArena.ClientArena

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
  "attribute_names": [
    "DEFAULT_ARENA_WORLD_ID", 
    "NONE_POSITION", 
    "VEHICLES_AWAIT_TIMEOUT", 
    "_ClientArena__getArenaPlans", 
    "_ClientArena__onArenaSettingsUpdate", 
    "_ClientArena__onBaseCaptured", 
    "_ClientArena__onBasePointsUpdate", 
    "_ClientArena__onCombatEquipmentUsed", 
    "_ClientArena__onFlagStateChanged", 
    "_ClientArena__onFlagTeamsReceived", 
    "_ClientArena__onInteractiveStats", 
    "_ClientArena__onOwnVehicleInsideRP", 
    "_ClientArena__onOwnVehicleLockedForRP", 
    "_ClientArena__onPeriodInfoUpdate", 
    "_ClientArena__onRadarInfoReceived", 
    "_ClientArena__onResourcePointStateChanged", 
    "_ClientArena__onUpdate", 
    "_ClientArena__onViewPoints", 
    "_ClientArena__preprocessVehicleInfo", 
    "_ClientArena__setVehiclePosition", 
    "_ClientArena__setupBBColliders", 
    "addVehInfo", 
    "arenaInfo", 
    "arenaObserverInfo", 
    "awaitVehiclesAdded", 
    "collideWithArenaBB", 
    "collideWithSpaceBB", 
    "destroy", 
    "getArenaBB", 
    "getClosestPointOnArenaBB", 
    "getSpaceBB", 
    "getVehicleType", 
    "getVseContextInstance", 
    "hasBonusCap", 
    "hasFogOfWarHiddenVehicles", 
    "hasObservers", 
    "invalidateVehiclesPosition", 
    "isAvatarReady", 
    "isFogOfWarEnabled", 
    "isPointInsideArenaBB", 
    "period", 
    "periodAdditionalInfo", 
    "periodEndTime", 
    "periodLength", 
    "positions", 
    "registerArenaInfo", 
    "registerArenaObserverInfo", 
    "registerTeamInfo", 
    "runVsePlan", 
    "settings", 
    "startVsePlans", 
    "statistics", 
    "stopVsePlan", 
    "teamBasesData", 
    "teamInfo", 
    "unregisterArenaInfo", 
    "unregisterArenaObserverInfo", 
    "unregisterTeamInfo", 
    "update", 
    "updateFogOfWar", 
    "updateGameModeSpecificStats", 
    "updateTeamHealthPercent", 
    "updateVehicleInfo", 
    "updateVehicleIsAlive", 
    "updateVehicleIsAvatarReady", 
    "updateVehicleIsTeamKiller", 
    "updateVehiclesFrags", 
    "updateVehiclesList", 
    "updateVehiclesPosition", 
    "updateVehiclesTkills", 
    "vehicles", 
    "viewPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientArena.ClientArena._ClientArena__getArenaPlans

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__onArenaSettingsUpdate

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__onBaseCaptured

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__onBasePointsUpdate

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__onCombatEquipmentUsed

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__onFlagStateChanged

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__onFlagTeamsReceived

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__onInteractiveStats

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__onOwnVehicleInsideRP

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__onOwnVehicleLockedForRP

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__onPeriodInfoUpdate

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__onRadarInfoReceived

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__onResourcePointStateChanged

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__onViewPoints

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__preprocessVehicleInfo

- Kind: method
- Signature: (self, vehID, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__setVehiclePosition

- Kind: method
- Signature: (self, vehID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena._ClientArena__setupBBColliders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.addVehInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.arenaInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.arenaObserverInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.awaitVehiclesAdded

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.collideWithArenaBB

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.collideWithSpaceBB

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.getArenaBB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.getClosestPointOnArenaBB

- Kind: method
- Signature: (self, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.getSpaceBB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.getVehicleType

- Kind: method
- Signature: (self, vehInfo, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.hasBonusCap

- Kind: method
- Signature: (self, bonusCap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.hasFogOfWarHiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.hasObservers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.invalidateVehiclesPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.isFogOfWarEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.isPointInsideArenaBB

- Kind: method
- Signature: (self, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.period

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.periodAdditionalInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.periodEndTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.periodLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.positions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.registerArenaInfo

- Kind: method
- Signature: (self, arenaInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.registerArenaObserverInfo

- Kind: method
- Signature: (self, arenaObserverInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.registerTeamInfo

- Kind: method
- Signature: (self, teamInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.runVsePlan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.startVsePlans

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.statistics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.stopVsePlan

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.teamBasesData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.teamInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.unregisterArenaInfo

- Kind: method
- Signature: (self, arenaInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.unregisterArenaObserverInfo

- Kind: method
- Signature: (self, arenaObserverInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.unregisterTeamInfo

- Kind: method
- Signature: (self, teamInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.updateFogOfWar

- Kind: method
- Signature: (self, fogOfWar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.updateGameModeSpecificStats

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.updateTeamHealthPercent

- Kind: method
- Signature: (self, percents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.updateVehicleInfo

- Kind: method
- Signature: (self, vehID, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.updateVehicleIsAlive

- Kind: method
- Signature: (self, vehID, compDescr, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.updateVehicleIsAvatarReady

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.updateVehicleIsTeamKiller

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.updateVehiclesFrags

- Kind: method
- Signature: (self, vehicleID, fragsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.updateVehiclesList

- Kind: method
- Signature: (self, vehInfoList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.updateVehiclesPosition

- Kind: method
- Signature: (self, vehID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.updateVehiclesTkills

- Kind: method
- Signature: (self, vehicleID, tkillsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.ClientArena.viewPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.ClientArena"
}

### ClientArena.CollisionResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "INSIDE", 
    "INTERSECTION", 
    "OUTSIDE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientArena.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### ClientArena.EXT_DATA_MODIFIERS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ClientArena.EXT_DATA_PROGRESSION_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ClientArena.EXT_DATA_SLOT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ClientArena.Plane

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "intersectSegment", 
    "testPoint"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientArena.Plane.intersectSegment

- Kind: method
- Signature: (self, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.Plane"
}

### ClientArena.Plane.testPoint

- Kind: method
- Signature: (self, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.Plane"
}

### ClientArena.TeamBaseProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TeamBaseProvider(points, invadersCnt, capturingStopped)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "capturingStopped", 
    "invadersCnt", 
    "points"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### ClientArena.TeamBaseProvider._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena.TeamBaseProvider"
}

### ClientArena.TeamBaseProvider._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TeamBaseProvider object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "ClientArena.TeamBaseProvider"
}

### ClientArena.TeamBaseProvider._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TeamBaseProvider object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "ClientArena.TeamBaseProvider"
}

### ClientArena.TeamBaseProvider.capturingStopped

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.TeamBaseProvider"
}

### ClientArena.TeamBaseProvider.invadersCnt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.TeamBaseProvider"
}

### ClientArena.TeamBaseProvider.points

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientArena.TeamBaseProvider"
}

### ClientArena._ArenaVehiclesAwaiter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onNewVehicleListReceived", 
    "_onVehicleAdded", 
    "_unsubscribe", 
    "destroy", 
    "set"
  ], 
  "bases": [
    "wg_async.AsyncEvent"
  ]
}

### ClientArena._ArenaVehiclesAwaiter._onNewVehicleListReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena._ArenaVehiclesAwaiter"
}

### ClientArena._ArenaVehiclesAwaiter._onVehicleAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena._ArenaVehiclesAwaiter"
}

### ClientArena._ArenaVehiclesAwaiter._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena._ArenaVehiclesAwaiter"
}

### ClientArena._ArenaVehiclesAwaiter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena._ArenaVehiclesAwaiter"
}

### ClientArena._ArenaVehiclesAwaiter.set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena._ArenaVehiclesAwaiter"
}

### ClientArena._BBCollider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_findClosestPointInside", 
    "_findClosestPointOutside", 
    "collide", 
    "getClosestPointOnBB", 
    "getMaxBounds", 
    "getMinBounds", 
    "isPointInsideBB"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientArena._BBCollider._findClosestPointInside

- Kind: method
- Signature: (self, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena._BBCollider"
}

### ClientArena._BBCollider._findClosestPointOutside

- Kind: method
- Signature: (self, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena._BBCollider"
}

### ClientArena._BBCollider.collide

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena._BBCollider"
}

### ClientArena._BBCollider.getClosestPointOnBB

- Kind: method
- Signature: (self, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena._BBCollider"
}

### ClientArena._BBCollider.getMaxBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena._BBCollider"
}

### ClientArena._BBCollider.getMinBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena._BBCollider"
}

### ClientArena._BBCollider.isPointInsideBB

- Kind: method
- Signature: (self, point3D)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientArena._BBCollider"
}

### ClientArena._convertToList

- Kind: function
- Signature: (vec4)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientArena._logger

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

### ClientArena.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### ClientArena.g_playerEvents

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

### ClientArena.makeMultiPlanProvider

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientArena.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientArena.preprocessBotName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientArena.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientArena.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientArena.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ClientArena.wg_await

- Kind: function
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

- ClientArena.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientArena.ATTACK_REASON — DECLARES_METHOD → ClientArena.ATTACK_REASON.getIndex (Runtime class dictionary)
- ClientArena.ATTACK_REASON — DECLARES_METHOD → ClientArena.ATTACK_REASON.getValue (Runtime class dictionary)
- ClientArena.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientArena.AsyncEvent — DECLARES_METHOD → ClientArena.AsyncEvent._cancel (Runtime class dictionary)
- ClientArena.AsyncEvent — DECLARES_METHOD → ClientArena.AsyncEvent.clear (Runtime class dictionary)
- ClientArena.AsyncEvent — DECLARES_METHOD → ClientArena.AsyncEvent.destroy (Runtime class dictionary)
- ClientArena.AsyncEvent — DECLARES_METHOD → ClientArena.AsyncEvent.is_set (Runtime class dictionary)
- ClientArena.AsyncEvent — DECLARES_METHOD → ClientArena.AsyncEvent.set (Runtime class dictionary)
- ClientArena.AsyncEvent — DECLARES_METHOD → ClientArena.AsyncEvent.wait (Runtime class dictionary)
- ClientArena.AsyncEvent — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- ClientArena.AsyncScope — DECLARES_METHOD → ClientArena.AsyncScope.destroy (Runtime class dictionary)
- ClientArena.AsyncScope — DECLARES_METHOD → ClientArena.AsyncScope.registerObject (Runtime class dictionary)
- ClientArena.AsyncScope — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientArena.BONUS_CAPS — DECLARES_METHOD → ClientArena.BONUS_CAPS.check (Runtime class dictionary)
- ClientArena.BONUS_CAPS — DECLARES_METHOD → ClientArena.BONUS_CAPS.checkAll (Runtime class dictionary)
- ClientArena.BONUS_CAPS — DECLARES_METHOD → ClientArena.BONUS_CAPS.checkAny (Runtime class dictionary)
- ClientArena.BONUS_CAPS — DECLARES_METHOD → ClientArena.BONUS_CAPS.get (Runtime class dictionary)
- ClientArena.BONUS_CAPS — DECLARES_METHOD → ClientArena.BONUS_CAPS.init (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers._initFromConfig (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers._initFromDescr (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers.descr (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers.domain (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers.get (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers.getConstantsModification (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers.getVehicleModification (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers.haveDomain (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers.haveScope (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers.id (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers.retrieveDescr (Runtime class dictionary)
- ClientArena.BattleModifiers — DECLARES_METHOD → ClientArena.BattleModifiers.scope (Runtime class dictionary)
- ClientArena.BattleModifiers — INHERITS → battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- ClientArena.BattleModifiers — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- ClientArena.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__getArenaPlans (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__onArenaSettingsUpdate (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__onBaseCaptured (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__onBasePointsUpdate (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__onCombatEquipmentUsed (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__onFlagStateChanged (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__onFlagTeamsReceived (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__onInteractiveStats (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__onOwnVehicleInsideRP (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__onOwnVehicleLockedForRP (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__onPeriodInfoUpdate (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__onRadarInfoReceived (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__onResourcePointStateChanged (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__onViewPoints (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__preprocessVehicleInfo (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__setVehiclePosition (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena._ClientArena__setupBBColliders (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.addVehInfo (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.awaitVehiclesAdded (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.collideWithArenaBB (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.collideWithSpaceBB (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.destroy (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.getArenaBB (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.getClosestPointOnArenaBB (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.getSpaceBB (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.getVehicleType (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.getVseContextInstance (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.hasBonusCap (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.invalidateVehiclesPosition (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.isPointInsideArenaBB (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.registerArenaInfo (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.registerArenaObserverInfo (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.registerTeamInfo (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.runVsePlan (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.startVsePlans (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.stopVsePlan (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.unregisterArenaInfo (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.unregisterArenaObserverInfo (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.unregisterTeamInfo (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.update (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.updateFogOfWar (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.updateGameModeSpecificStats (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.updateTeamHealthPercent (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.updateVehicleInfo (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.updateVehicleIsAlive (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.updateVehicleIsAvatarReady (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.updateVehicleIsTeamKiller (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.updateVehiclesFrags (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.updateVehiclesList (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.updateVehiclesPosition (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_METHOD → ClientArena.ClientArena.updateVehiclesTkills (Runtime class dictionary)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.arenaInfo (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.arenaObserverInfo (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.hasFogOfWarHiddenVehicles (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.hasObservers (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.isAvatarReady (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.isFogOfWarEnabled (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.period (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.periodAdditionalInfo (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.periodEndTime (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.periodLength (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.positions (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.settings (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.statistics (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.teamBasesData (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.teamInfo (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.vehicles (Runtime property descriptor)
- ClientArena.ClientArena — DECLARES_PROPERTY → ClientArena.ClientArena.viewPoints (Runtime property descriptor)
- ClientArena.ClientArena — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientArena.CollisionResult — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientArena.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- ClientArena.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- ClientArena.Plane — DECLARES_METHOD → ClientArena.Plane.intersectSegment (Runtime class dictionary)
- ClientArena.Plane — DECLARES_METHOD → ClientArena.Plane.testPoint (Runtime class dictionary)
- ClientArena.Plane — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientArena.TeamBaseProvider — DECLARES_METHOD → ClientArena.TeamBaseProvider._asdict (Runtime class dictionary)
- ClientArena.TeamBaseProvider — DECLARES_METHOD → ClientArena.TeamBaseProvider._make (Runtime class dictionary)
- ClientArena.TeamBaseProvider — DECLARES_METHOD → ClientArena.TeamBaseProvider._replace (Runtime class dictionary)
- ClientArena.TeamBaseProvider — DECLARES_PROPERTY → ClientArena.TeamBaseProvider.capturingStopped (Runtime property descriptor)
- ClientArena.TeamBaseProvider — DECLARES_PROPERTY → ClientArena.TeamBaseProvider.invadersCnt (Runtime property descriptor)
- ClientArena.TeamBaseProvider — DECLARES_PROPERTY → ClientArena.TeamBaseProvider.points (Runtime property descriptor)
- ClientArena.TeamBaseProvider — INHERITS → __builtin__.tuple (Runtime class __bases__)
- ClientArena._ArenaVehiclesAwaiter — DECLARES_METHOD → ClientArena._ArenaVehiclesAwaiter._onNewVehicleListReceived (Runtime class dictionary)
- ClientArena._ArenaVehiclesAwaiter — DECLARES_METHOD → ClientArena._ArenaVehiclesAwaiter._onVehicleAdded (Runtime class dictionary)
- ClientArena._ArenaVehiclesAwaiter — DECLARES_METHOD → ClientArena._ArenaVehiclesAwaiter._unsubscribe (Runtime class dictionary)
- ClientArena._ArenaVehiclesAwaiter — DECLARES_METHOD → ClientArena._ArenaVehiclesAwaiter.destroy (Runtime class dictionary)
- ClientArena._ArenaVehiclesAwaiter — DECLARES_METHOD → ClientArena._ArenaVehiclesAwaiter.set (Runtime class dictionary)
- ClientArena._ArenaVehiclesAwaiter — INHERITS → wg_async.AsyncEvent (Runtime class __bases__)
- ClientArena._BBCollider — DECLARES_METHOD → ClientArena._BBCollider._findClosestPointInside (Runtime class dictionary)
- ClientArena._BBCollider — DECLARES_METHOD → ClientArena._BBCollider._findClosestPointOutside (Runtime class dictionary)
- ClientArena._BBCollider — DECLARES_METHOD → ClientArena._BBCollider.collide (Runtime class dictionary)
- ClientArena._BBCollider — DECLARES_METHOD → ClientArena._BBCollider.getClosestPointOnBB (Runtime class dictionary)
- ClientArena._BBCollider — DECLARES_METHOD → ClientArena._BBCollider.getMaxBounds (Runtime class dictionary)
- ClientArena._BBCollider — DECLARES_METHOD → ClientArena._BBCollider.getMinBounds (Runtime class dictionary)
- ClientArena._BBCollider — DECLARES_METHOD → ClientArena._BBCollider.isPointInsideBB (Runtime class dictionary)
- ClientArena._BBCollider — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientArena.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- ClientArena — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- ClientArena — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- ClientArena — IMPORTS → ArenaType (Runtime module namespace reference)
- ClientArena — IMPORTS → BigWorld (Runtime module namespace reference)
- ClientArena — IMPORTS → Event (Runtime module namespace reference)
- ClientArena — IMPORTS → Math (Runtime module namespace reference)
- ClientArena — IMPORTS → arena_component_system.client_arena_component_assembler (Runtime module namespace reference)
- ClientArena — IMPORTS → arena_vscript_config.config (Runtime module namespace reference)
- ClientArena — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- ClientArena — IMPORTS → items.vehicles (Runtime module namespace reference)
- ClientArena — IMPORTS → logging (Runtime module namespace reference)
- ClientArena — IMPORTS → weakref (Runtime module namespace reference)
- ClientArena — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:34Z | runtime_introspection | Read-only REPL inventory: 152 symbols and 149 relationships.
