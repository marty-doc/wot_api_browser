# gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction runtime API

- Module: gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:18Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "BattleResultsSubPresenter", 
    "IBattleResultsService", 
    "PlayerSatisfactionModel", 
    "PlayerSatisfactionStates", 
    "PlayerSatisfactionSubPresenter", 
    "RatingEnum", 
    "TYPE_CHECKING", 
    "_CHOICE_TO_RATING_MAP", 
    "_RATING_TO_CHOICE_MAP", 
    "_logger", 
    "args2params", 
    "dependency", 
    "logging", 
    "playerSatisfactionSchema"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS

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

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_battleResults", 
    "addSubPresenter", 
    "createContextMenu", 
    "createToolTipContent", 
    "finalize", 
    "getBattleResults", 
    "getViewModelType", 
    "initialize", 
    "packBattleResults", 
    "removeSubPacker"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getIsPlayerSatisfactionInterfaceEnabled", 
    "getState", 
    "onSatisfactionRatingSelected", 
    "setIsPlayerSatisfactionInterfaceEnabled", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.getIsPlayerSatisfactionInterfaceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.setIsPlayerSatisfactionInterfaceEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
    "enum.Enum"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PlayerSatisfactionSubPresenter__battleResults", 
    "_getEvents", 
    "arenaUniqueId", 
    "getViewModelType", 
    "packBattleResults", 
    "selectedChoice", 
    "viewModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.arenaUniqueId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.selectedChoice

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.RatingEnum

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

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction._logger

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

### gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.args2params

- Kind: function
- Signature: (*types)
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

- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.postResult (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.getIsPlayerSatisfactionInterfaceEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.setIsPlayerSatisfactionInterfaceEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.selectedChoice (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.arenaUniqueId (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.PlayerSatisfactionSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction.RatingEnum — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.player_satisfaction — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:30Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 54 relationships.
