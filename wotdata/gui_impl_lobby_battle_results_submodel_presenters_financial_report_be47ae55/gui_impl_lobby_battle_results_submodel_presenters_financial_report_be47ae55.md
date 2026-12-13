# gui.impl.lobby.battle_results.submodel_presenters.financial_report runtime API

- Module: gui.impl.lobby.battle_results.submodel_presenters.financial_report
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:54:27Z
- Symbols: 233
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.submodel_presenters.financial_report

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "AdditionalBonusModel", 
    "BattleResultsSubPresenter", 
    "BigWorld", 
    "BonusStates", 
    "CreditsStatisticsPacker", 
    "CrystalsDetailsPacker", 
    "CurrencyRecordsItemModel", 
    "FinancialReportModel", 
    "FinancialReportSubPresenter", 
    "FreeXpDetailsPacker", 
    "GoldStatisticsPacker", 
    "IGameSessionController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "ManageableBonusSubPresenter", 
    "PREMIUM_TYPE", 
    "PremiumConfigs", 
    "PremiumXpBonusRestriction", 
    "RS_TIER", 
    "WOT_PLUS_TIER_MAP", 
    "XpDetailsPacker", 
    "_RECORD", 
    "ceil", 
    "dependency", 
    "events", 
    "first", 
    "getAccountStatusToBRPS", 
    "getAdditionalXPFactor10FromResult", 
    "getAdditionalXpBonusDiff", 
    "getAdditionalXpBonusStatus", 
    "getBuyPremiumUrl", 
    "getLeftAdditionalBonus", 
    "getWotPlusShopUrl", 
    "isAddXpBonusStatusAcceptable", 
    "isAdditionalXpBonusAvailable", 
    "partial", 
    "premacc_helpers", 
    "server_settings", 
    "showDailyExpPageView", 
    "showShop", 
    "time_utils", 
    "typing"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS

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

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_initialize", 
    "getBonusMultiplier", 
    "getCreditsThreshold", 
    "getDailyAppliedAdditionalXP", 
    "getDurationInDays", 
    "getHasAnyPremium", 
    "getHasBasicPremium", 
    "getHasPenalties", 
    "getHasPremium", 
    "getIsXpBonusEnabled", 
    "getLeftBonusCount", 
    "getLocalStorage", 
    "getRestriction", 
    "getState", 
    "getWasPremium", 
    "getWotPlusType", 
    "getXpDiff", 
    "onLocalStorageUpdated", 
    "onPremiumXpBonusApplied", 
    "onShowDetails", 
    "setBonusMultiplier", 
    "setCreditsThreshold", 
    "setDailyAppliedAdditionalXP", 
    "setDurationInDays", 
    "setHasAnyPremium", 
    "setHasBasicPremium", 
    "setHasPenalties", 
    "setHasPremium", 
    "setIsXpBonusEnabled", 
    "setLeftBonusCount", 
    "setLocalStorage", 
    "setRestriction", 
    "setState", 
    "setWasPremium", 
    "setWotPlusType", 
    "setXpDiff"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getBonusMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getCreditsThreshold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getDailyAppliedAdditionalXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getDurationInDays

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasAnyPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasBasicPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasPenalties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getIsXpBonusEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getLeftBonusCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getLocalStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getWasPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getWotPlusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getXpDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setBonusMultiplier

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setCreditsThreshold

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setDailyAppliedAdditionalXP

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setDurationInDays

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasAnyPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasBasicPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasPenalties

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setIsXpBonusEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setLeftBonusCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setLocalStorage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setRestriction

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setWasPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setWotPlusType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setXpDiff

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter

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

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BonusStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "PLUSEARNINGS", 
    "PLUSINFO", 
    "PLUSYOUROCK", 
    "PREMIUMADVERTISING", 
    "PREMIUMBONUS", 
    "PREMIUMEARNINGS", 
    "PREMIUMINFO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getEarnedConfig", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker._getEarnedConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "ACHIEVEMENT_CREDITS", 
    "ACHIEVEMENT_FREE_XP", 
    "ACHIEVEMENT_XP", 
    "ADDITIONAL_BONUS_FREE_XP", 
    "ADDITIONAL_BONUS_XP", 
    "AFK_VIOLATION", 
    "AOGAS_FACTOR", 
    "AUTO_EQUIP_CREDITS", 
    "AUTO_EQUIP_CRYSTALS", 
    "AUTO_LOAD_CREDITS", 
    "AUTO_REPAIR_CREDITS", 
    "BASE_EARNED_CREDITS", 
    "BATTLE_PAYMENTS_CREDITS", 
    "BOOSTERS_CREDITS", 
    "BOOSTERS_FREE_XP", 
    "BOOSTERS_XP", 
    "COMMON_CURRENCY", 
    "CREDITS", 
    "CRYSTAL", 
    "DESERTER_VIOLATION", 
    "EVENT_CRYSTALS", 
    "EVENT_FREE_XP", 
    "EVENT_PAYMENTS_CREDITS", 
    "EVENT_XP", 
    "FIRST_WIN_FREE_XP", 
    "FIRST_WIN_XP", 
    "FREE_XP", 
    "FREE_XP_PIGGY_BANK", 
    "FRIENDLY_FIRE_COMPENSATION_CREDITS", 
    "FRIENDLY_FIRE_PENALTY_CREDITS", 
    "FRIENDLY_FIRE_PENALTY_XP", 
    "GOLD", 
    "GOLD_EVENT_PAYMENTS", 
    "GOLD_PIGGY_BANK", 
    "HOLIDAY_OPS_CREDITS", 
    "HOLIDAY_OPS_FREE_XP", 
    "HOLIDAY_OPS_XP", 
    "IGR_BONUS_FREE_XP", 
    "IGR_BONUS_XP", 
    "INTERMEDIATE_TOTAL_CREDITS", 
    "INTERMEDIATE_TOTAL_GOLD", 
    "MILITARY_MANEUVERS_FREE_XP", 
    "ORIGINAL_CRYSTALS", 
    "ORIGINAL_FREE_XP", 
    "ORIGINAL_XP", 
    "PET_SYSTEM_BONUS_CREDITS", 
    "PET_SYSTEM_BONUS_XP", 
    "PIGGY_BANK_CREDITS", 
    "PREMIUM_VEHICLE_FREE_XP", 
    "PREMIUM_VEHICLE_XP", 
    "REFERRAL_BONUS_CREDITS", 
    "REFERRAL_BONUS_XP", 
    "SQUAD_BONUS_CREDITS", 
    "SQUAD_BONUS_XP", 
    "SQUAD_PENALTY_XP", 
    "SUICIDE_VIOLATION", 
    "TACTICAL_TRAINING_XP", 
    "TOTAL_CREDITS", 
    "TOTAL_CRYSTALS", 
    "TOTAL_FREE_XP", 
    "TOTAL_GOLD", 
    "TOTAL_XP", 
    "WOT_PLUS_BONUS_CREDITS", 
    "WOT_PLUS_BONUS_FREE_XP", 
    "WOT_PLUS_BONUS_XP", 
    "WOT_PLUS_PRO_BOOST_CREDITS", 
    "WOT_PLUS_PRO_BOOST_FREE_XP", 
    "WOT_PLUS_PRO_BOOST_XP", 
    "XP_COST", 
    "_initialize", 
    "getBaseValue", 
    "getCurrencyType", 
    "getDetailedItemRecords", 
    "getDetailedItemRecordsType", 
    "getParamName", 
    "getPremiumValue", 
    "setBaseValue", 
    "setCurrencyType", 
    "setDetailedItemRecords", 
    "setParamName", 
    "setPremiumValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getBaseValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getCurrencyType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecordsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getParamName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getPremiumValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setBaseValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setCurrencyType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setDetailedItemRecords

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setParamName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setPremiumValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "credits", 
    "crystals", 
    "freeXp", 
    "getCreditsType", 
    "getCrystalsType", 
    "getFreeXpType", 
    "getGoldType", 
    "getXpType", 
    "gold", 
    "xp"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.crystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.freeXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getCreditsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getCrystalsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getFreeXpType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getGoldType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getXpType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FinancialReportSubPresenter__onXpBonusStatusChanged", 
    "_getCallbacks", 
    "_getListeners", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._FinancialReportSubPresenter__onXpBonusStatusChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getEarnedConfig", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker._getEarnedConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ManageableBonusSubPresenter__gameSession", 
    "_ManageableBonusSubPresenter__itemsCache", 
    "_ManageableBonusSubPresenter__lobbyContext", 
    "_ManageableBonusSubPresenter__onLocalStorageUpdated", 
    "_ManageableBonusSubPresenter__onPremiumStatusChanged", 
    "_ManageableBonusSubPresenter__onServerSettingsChanged", 
    "_ManageableBonusSubPresenter__onWotPlusChanged", 
    "_ManageableBonusSubPresenter__onXpBonusApplied", 
    "_ManageableBonusSubPresenter__onXpBonusStatusChanged", 
    "_ManageableBonusSubPresenter__wotPlusController", 
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_onShowDetails", 
    "arenaUniqueID", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._onShowDetails

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.PremiumConfigs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.PremiumXpBonusRestriction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "DEPRECATEDRESULTS", 
    "FASTEREDUCATIONCREWACTIVE", 
    "FASTEREDUCATIONCREWNOTACTIVE", 
    "INVALIDBATTLETYPE", 
    "ISAPPLIED", 
    "ISNOTVICTORY", 
    "NOCREW", 
    "NORESTRICTION", 
    "NOTAPPLYINGERROR", 
    "NOVEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.RS_TIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getEarnedConfig", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker._getEarnedConfig

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker"
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report._RECORD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ceil

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.getAccountStatusToBRPS

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.getAdditionalXPFactor10FromResult

- Kind: function
- Signature: (result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.getAdditionalXpBonusDiff

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.getAdditionalXpBonusStatus

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.getBuyPremiumUrl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.getLeftAdditionalBonus

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.getWotPlusShopUrl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.isAddXpBonusStatusAcceptable

- Kind: function
- Signature: (status, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.isAdditionalXpBonusAvailable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.showDailyExpPageView

- Kind: function
- Signature: (exitEvent=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.showShop

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getBonusMultiplier (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getCreditsThreshold (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getDailyAppliedAdditionalXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getDurationInDays (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasAnyPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasBasicPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasPenalties (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getIsXpBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getLeftBonusCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getLocalStorage (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getRestriction (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getWasPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getWotPlusType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getXpDiff (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setBonusMultiplier (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setCreditsThreshold (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setDailyAppliedAdditionalXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setDurationInDays (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasAnyPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasBasicPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasPenalties (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setIsXpBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setLeftBonusCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setLocalStorage (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setRestriction (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setWasPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setWotPlusType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setXpDiff (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BonusStates — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker._getEarnedConfig (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker._getExtractors (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker._getExtractors (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getBaseValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getCurrencyType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecords (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecordsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getParamName (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getPremiumValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setBaseValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setCurrencyType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setDetailedItemRecords (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setParamName (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setPremiumValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getCreditsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getCrystalsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getFreeXpType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getGoldType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getXpType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.credits (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.crystals (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.freeXp (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.gold (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.xp (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._FinancialReportSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker._getEarnedConfig (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker._getExtractors (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker._getExtractors (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._onShowDetails (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter.arenaUniqueID (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.PremiumConfigs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.PremiumXpBonusRestriction — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker._getEarnedConfig (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker — DECLARES_METHOD → gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker._getExtractors (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report._RECORD — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report — IMPORTS → gui.impl.lobby.premacc.premacc_helpers (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report — IMPORTS → helpers.server_settings (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:27Z | runtime_introspection | Read-only REPL inventory: 233 symbols and 223 relationships.
