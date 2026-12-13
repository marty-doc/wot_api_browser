# gui.impl.battle.postmortem_panel.postmortem_panel_view runtime API

- Module: gui.impl.battle.postmortem_panel.postmortem_panel_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:32Z
- Symbols: 113
- Resources: 0

## Runtime symbols

### gui.impl.battle.postmortem_panel.postmortem_panel_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BONUS_TYPE", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "DeathCamEvent", 
    "IBattleSessionProvider", 
    "PlayerSatisfactionRating", 
    "PostmortemInfoPanelViewModel", 
    "PostmortemPanelView", 
    "R", 
    "RateButtonEnum", 
    "SELECTION_ORDER", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_COMMON_TO_MODEL_ENUM_MAP", 
    "_MODEL_TO_COMMON_ENUM_MAP", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "avatar_getter", 
    "dependency", 
    "g_playerEvents", 
    "logging", 
    "playSoundForRating", 
    "playerSatisfactionSchema", 
    "typing"
  ]
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE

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

### gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.DeathCamEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BEFORE_SIMULATION", 
    "DEATH_CAM_HIDDEN", 
    "DEATH_CAM_SPECTATOR_MODE", 
    "DEATH_CAM_STATE", 
    "EventType", 
    "SIMULATION_EXCL_FADES", 
    "SIMULATION_INCL_FADES", 
    "State"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PlayerSatisfactionRating

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BETTER", 
    "NONE", 
    "USUAL", 
    "WORSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getHasLivesAvailable", 
    "getIsBlinking", 
    "getIsFreecamAvailable", 
    "getIsFrontline", 
    "getIsRatingWidgetEnabled", 
    "getIsRatingWidgetVisible", 
    "getRatingButtons", 
    "getRatingButtonsType", 
    "onRateButtonClick", 
    "setHasLivesAvailable", 
    "setIsBlinking", 
    "setIsFreecamAvailable", 
    "setIsFrontline", 
    "setIsRatingWidgetEnabled", 
    "setIsRatingWidgetVisible", 
    "setRatingButtons"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getHasLivesAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getIsBlinking

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getIsFreecamAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getIsFrontline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getIsRatingWidgetEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getIsRatingWidgetVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getRatingButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getRatingButtonsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.setHasLivesAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.setIsBlinking

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.setIsFreecamAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.setIsFrontline

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.setIsRatingWidgetEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.setIsRatingWidgetVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.setRatingButtons

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_PostmortemPanelView__BLINK_DURATION", 
    "_PostmortemPanelView__onKillCamStateChanged", 
    "_PostmortemPanelView__onPostMortemSwitched", 
    "_PostmortemPanelView__onRateButtonClick", 
    "_PostmortemPanelView__startHint", 
    "_PostmortemPanelView__stopHint", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_onRoundFinished", 
    "_setButtonConfig", 
    "isRatingWidgetEnabled", 
    "sessionProvider", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._PostmortemPanelView__onKillCamStateChanged

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._PostmortemPanelView__onPostMortemSwitched

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._PostmortemPanelView__onRateButtonClick

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._PostmortemPanelView__startHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._PostmortemPanelView__stopHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._onRoundFinished

- Kind: method
- Signature: (self, winnerTeam, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._setButtonConfig

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView.isRatingWidgetEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.RateButtonEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BETTER", 
    "UNSET", 
    "USUAL", 
    "WORSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewFlags"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings"
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view._logger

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

### gui.impl.battle.postmortem_panel.postmortem_panel_view.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.postmortem_panel.postmortem_panel_view.g_playerEvents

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

### gui.impl.battle.postmortem_panel.postmortem_panel_view.playSoundForRating

- Kind: function
- Signature: (rating)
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

- gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE.check (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE.checkAll (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE.checkAny (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE.get (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.BONUS_TYPE.init (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer.destroy (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.DeathCamEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PlayerSatisfactionRating — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getHasLivesAvailable (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getIsBlinking (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getIsFreecamAvailable (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getIsFrontline (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getIsRatingWidgetEnabled (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getIsRatingWidgetVisible (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getRatingButtons (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.getRatingButtonsType (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.setHasLivesAvailable (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.setIsBlinking (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.setIsFreecamAvailable (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.setIsFrontline (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.setIsRatingWidgetEnabled (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.setIsRatingWidgetVisible (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel.setRatingButtons (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemInfoPanelViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._PostmortemPanelView__onKillCamStateChanged (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._PostmortemPanelView__onPostMortemSwitched (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._PostmortemPanelView__onRateButtonClick (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._PostmortemPanelView__startHint (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._PostmortemPanelView__stopHint (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._finalize (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._getEvents (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._initialize (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._onRoundFinished (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView._setButtonConfig (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView — DECLARES_PROPERTY → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView.isRatingWidgetEnabled (Runtime property descriptor)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView — DECLARES_PROPERTY → gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView.viewModel (Runtime property descriptor)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.PostmortemPanelView — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.RateButtonEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewFlags — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings — DECLARES_METHOD → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.battle.postmortem_panel.postmortem_panel_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.postmortem_panel.postmortem_panel_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.battle.postmortem_panel.postmortem_panel_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.battle.postmortem_panel.postmortem_panel_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.battle.postmortem_panel.postmortem_panel_view — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.impl.battle.postmortem_panel.postmortem_panel_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.postmortem_panel.postmortem_panel_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.battle.postmortem_panel.postmortem_panel_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:32Z | runtime_introspection | Read-only REPL inventory: 113 symbols and 116 relationships.
