# battle_royale_client_cgf_module runtime API

- Module: battle_royale_client_cgf_module
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:00Z
- Symbols: 133
- Resources: 0

## Runtime symbols

### battle_royale_client_cgf_module

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "AdaptationHealthRestoreAbilityPart", 
    "AdaptationHealthRestoreEffectArea", 
    "AdaptationHealthRestoreEffectSystem", 
    "AffectComponentsSystem", 
    "AreaAbilityVisualizationSystem", 
    "AreaAbilityVisualizer", 
    "BattlegroundSequenceSystem", 
    "BerserkerEffectObjectsSystem", 
    "CGF", 
    "ClientBattleRoyaleAbilitiesModule", 
    "ClientBattleRoyaleCommonModule", 
    "ClientBattleRoyaleSteelHunterModule", 
    "CorrodingShotPreparingComponent", 
    "CorrodingShotPreparingNodeComponent", 
    "CorrodingShotPreparingSystem", 
    "DeathZoneDrawSystem", 
    "DeathZonesModule", 
    "DynamicObjectsCacheLoaderSystem", 
    "HealthRestoreAbilitySystem", 
    "IS_EDITOR", 
    "InfluenceZoneEquipmentComponent", 
    "InfluenceZoneMultiVisualizer", 
    "InfluenceZoneTerrainArea", 
    "InfluenceZoneVisualizationSystem", 
    "LootSensorComponent", 
    "LootSensorSystem", 
    "LootTransparencyTriggerComponent", 
    "MineFieldSystem", 
    "PlaneLootAirdropSystem", 
    "SelfBuffComponent", 
    "SelfBuffNodeComponent", 
    "SelfBuffSystem", 
    "ShotPassionComponent", 
    "ShotPassionNodeComponent", 
    "ShotPassionSystem", 
    "ThunderStrikeSystem", 
    "ThunderStrikeVisualizer", 
    "VehicleHighlightSystem", 
    "absolute_import", 
    "bonusCapsPredicate", 
    "registerModule"
  ]
}

### battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS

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

### battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS"
}

### battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS"
}

### battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS"
}

### battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS"
}

### battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreAbilityPart

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "cycleAnimation", 
    "domain", 
    "editorTitle", 
    "endAnimation", 
    "startAnimation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "teamMateRestoringRadius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "HealthRestoreCreated", 
    "Reactions", 
    "RemoveDelayedAccess", 
    "ResourceActivated", 
    "RestoreAbilityPartAccess", 
    "TransformAccess", 
    "UpdateProgressDeactivated", 
    "VehicleAccess", 
    "VehicleAdaptationAccess", 
    "VehicleAdaptationActivated", 
    "VehicleAdaptationDeactivated", 
    "calculateEquipmentTime", 
    "createParts", 
    "findEffectRoots", 
    "findEquipComp", 
    "getChildren", 
    "getEquipment", 
    "getVehicleAppearance", 
    "hideHealthGlowEffect", 
    "inBattleUpgradeCompleted", 
    "initializeEffect", 
    "iterParts", 
    "loadPostEffect", 
    "onBWComponentAdded", 
    "onResourcesLoaded", 
    "onResourcesLoadedAdded", 
    "scheduleDestroy", 
    "showHealthGlowEffect", 
    "spawnCycleAnimation", 
    "spawnEffect", 
    "spawnEndAnimation", 
    "spawnStartAnimation", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.calculateEquipmentTime

- Kind: method
- Signature: (cls, bwComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.createParts

- Kind: method
- Signature: (self, config, appearance, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.findEffectRoots

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.findEquipComp

- Kind: method
- Signature: (self, gameObject, vehicleAdaptationAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.getChildren

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.getEquipment

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.getVehicleAppearance

- Kind: method
- Signature: (gameObject, vehicleAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.hideHealthGlowEffect

- Kind: method
- Signature: (self, bwComponent, entityGameObject, restoreAbilityAccess, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.inBattleUpgradeCompleted

- Kind: method
- Signature: (self, gameObject, vehicleAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.initializeEffect

- Kind: method
- Signature: (self, effectGO, effectComponent, vehicleAdaptationAccess, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.iterParts

- Kind: method
- Signature: (self, effectRoot, restoreAbilityAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.loadPostEffect

- Kind: method
- Signature: (cls, postEffectTarget, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.onBWComponentAdded

- Kind: method
- Signature: (self, gameObject, vehicleAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.onResourcesLoaded

- Kind: method
- Signature: (self, vehicleAdaptationAccess, effectGO, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.onResourcesLoadedAdded

- Kind: method
- Signature: (self, resource, effectRoot, restoreAbilityAccess, vehicleAdaptationAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.scheduleDestroy

- Kind: method
- Signature: (self, effectRoot, duration, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.showHealthGlowEffect

- Kind: method
- Signature: (self, gameObject, vehicleAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.spawnCycleAnimation

- Kind: method
- Signature: (self, partComponent, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.spawnEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.spawnEndAnimation

- Kind: method
- Signature: (self, partComponent, gameObject, effectRoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.spawnStartAnimation

- Kind: method
- Signature: (self, partComponent, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem"
}

### battle_royale_client_cgf_module.AffectComponentsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "FireCircleActivated", 
    "FireCircleDeactivated", 
    "Reactions", 
    "RepairActivated", 
    "RepairDeactivated", 
    "TrapActivated", 
    "TrapDeactivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.AffectComponentsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AffectComponentsSystem"
}

### battle_royale_client_cgf_module.AreaAbilityVisualizationSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "HealthRestoreActivated", 
    "Reactions", 
    "ThunderStrikeActivated", 
    "TransformAccess", 
    "VisualizerActivated", 
    "ZonesCircleActivated", 
    "_AreaAbilityVisualizationSystem__applyScale", 
    "_AreaAbilityVisualizationSystem__resizeVisualizer", 
    "checkManualRadius", 
    "resizeHealthRestoreAbilityCircle", 
    "resizeThunderTransform", 
    "resizeZonesCircle", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.AreaAbilityVisualizationSystem._AreaAbilityVisualizationSystem__applyScale

- Kind: method
- Signature: (self, transformComponent, radius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AreaAbilityVisualizationSystem"
}

### battle_royale_client_cgf_module.AreaAbilityVisualizationSystem._AreaAbilityVisualizationSystem__resizeVisualizer

- Kind: method
- Signature: (self, visualizer, radius, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AreaAbilityVisualizationSystem"
}

### battle_royale_client_cgf_module.AreaAbilityVisualizationSystem.checkManualRadius

- Kind: method
- Signature: (self, visualizer, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AreaAbilityVisualizationSystem"
}

### battle_royale_client_cgf_module.AreaAbilityVisualizationSystem.resizeHealthRestoreAbilityCircle

- Kind: method
- Signature: (self, visualizer, area, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AreaAbilityVisualizationSystem"
}

### battle_royale_client_cgf_module.AreaAbilityVisualizationSystem.resizeThunderTransform

- Kind: method
- Signature: (self, visualizer, thunderStrike, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AreaAbilityVisualizationSystem"
}

### battle_royale_client_cgf_module.AreaAbilityVisualizationSystem.resizeZonesCircle

- Kind: method
- Signature: (self, visualizer, zonesCircle, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AreaAbilityVisualizationSystem"
}

### battle_royale_client_cgf_module.AreaAbilityVisualizationSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.AreaAbilityVisualizationSystem"
}

### battle_royale_client_cgf_module.AreaAbilityVisualizer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "areaTransform", 
    "domain", 
    "editorTitle", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.BattlegroundSequenceSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Deactivate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.BattlegroundSequenceSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.BattlegroundSequenceSystem"
}

### battle_royale_client_cgf_module.BerserkerEffectObjectsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Activate", 
    "Deactivate", 
    "Iterate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.BerserkerEffectObjectsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.BerserkerEffectObjectsSystem"
}

### battle_royale_client_cgf_module.ClientBattleRoyaleAbilitiesModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.ClientBattleRoyaleCommonModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.ClientBattleRoyaleSteelHunterModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.CorrodingShotPreparingComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "gunNode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.CorrodingShotPreparingNodeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "effectPathTemplate", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.CorrodingShotPreparingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleUpgradeDeactivated", 
    "Reactions", 
    "VehicleShotActivated", 
    "VehicleShotDeactivated", 
    "_CorrodingShotPreparingSystem__guiSessionProvider", 
    "_CorrodingShotPreparingSystem__launch", 
    "_CorrodingShotPreparingSystem__setupVFX", 
    "inBattleUpgradeCompleted", 
    "stopVisualizeAbility", 
    "update", 
    "visualizeAbility"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__launch

- Kind: method
- Signature: (self, vehicleAbilityComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.CorrodingShotPreparingSystem"
}

### battle_royale_client_cgf_module.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__setupVFX

- Kind: method
- Signature: (self, nodeGO, vehicle, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.CorrodingShotPreparingSystem"
}

### battle_royale_client_cgf_module.CorrodingShotPreparingSystem.inBattleUpgradeCompleted

- Kind: method
- Signature: (self, vehicleAbilityComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.CorrodingShotPreparingSystem"
}

### battle_royale_client_cgf_module.CorrodingShotPreparingSystem.stopVisualizeAbility

- Kind: method
- Signature: (self, gameObject, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.CorrodingShotPreparingSystem"
}

### battle_royale_client_cgf_module.CorrodingShotPreparingSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.CorrodingShotPreparingSystem"
}

### battle_royale_client_cgf_module.CorrodingShotPreparingSystem.visualizeAbility

- Kind: method
- Signature: (self, vehicleAbilityComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.CorrodingShotPreparingSystem"
}

### battle_royale_client_cgf_module.DeathZoneDrawSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "DeathZonesIterate", 
    "Reactions", 
    "SettingsCreate", 
    "_DeathZoneDrawSystem__getBoundingBox", 
    "_checkSide", 
    "_drawZones", 
    "_setBoundsVisibility", 
    "_updateZones", 
    "commonUpdate", 
    "onMappingLoaded", 
    "onProcess", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.DeathZoneDrawSystem._DeathZoneDrawSystem__getBoundingBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.DeathZoneDrawSystem"
}

### battle_royale_client_cgf_module.DeathZoneDrawSystem._checkSide

- Kind: method
- Signature: (self, x, y, mask, state, deathZones)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.DeathZoneDrawSystem"
}

### battle_royale_client_cgf_module.DeathZoneDrawSystem._drawZones

- Kind: method
- Signature: (self, zoneID, deathZones)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.DeathZoneDrawSystem"
}

### battle_royale_client_cgf_module.DeathZoneDrawSystem._setBoundsVisibility

- Kind: method
- Signature: (self, x, y, state, deathZones)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.DeathZoneDrawSystem"
}

### battle_royale_client_cgf_module.DeathZoneDrawSystem._updateZones

- Kind: method
- Signature: (self, deathZones)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.DeathZoneDrawSystem"
}

### battle_royale_client_cgf_module.DeathZoneDrawSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.DeathZoneDrawSystem"
}

### battle_royale_client_cgf_module.DeathZoneDrawSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.DeathZoneDrawSystem"
}

### battle_royale_client_cgf_module.DeathZoneDrawSystem.onProcess

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.DeathZoneDrawSystem"
}

### battle_royale_client_cgf_module.DeathZoneDrawSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.DeathZoneDrawSystem"
}

### battle_royale_client_cgf_module.DeathZonesModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.DynamicObjectsCacheLoaderSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DynamicObjectsCacheActivated", 
    "DynamicObjectsCacheDeactivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.DynamicObjectsCacheLoaderSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.DynamicObjectsCacheLoaderSystem"
}

### battle_royale_client_cgf_module.HealthRestoreAbilitySystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.ISystem"
  ]
}

### battle_royale_client_cgf_module.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale_client_cgf_module.InfluenceZoneEquipmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "radius", 
    "setupEquipment", 
    "userVisible", 
    "zoneRadius", 
    "zonesCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.InfluenceZoneEquipmentComponent.setupEquipment

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.InfluenceZoneEquipmentComponent"
}

### battle_royale_client_cgf_module.InfluenceZoneMultiVisualizer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "influencePrefab", 
    "rotateFromCenter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.InfluenceZoneTerrainArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "domain", 
    "dropOffset", 
    "editorTitle", 
    "fullZoneVisual", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CUT_OFF_ANGLE", 
    "CUT_OFF_DISTANCE", 
    "InfluenceZoneActivated", 
    "Reactions", 
    "TerrainAreaActivated", 
    "TerrainAreaDeactivated", 
    "ZonePrefabLoaderActivated", 
    "ZonePrefabLoaderDeactivated", 
    "onInfluenceZoneSpawn", 
    "terrainAreaDestroy", 
    "terrainAreaInit", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem.onInfluenceZoneSpawn

- Kind: method
- Signature: (self, influenceZone, go, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem"
}

### battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem.terrainAreaDestroy

- Kind: method
- Signature: (self, terrainArea)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem"
}

### battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem.terrainAreaInit

- Kind: method
- Signature: (self, transform, influenceZoneEquipment, terrainArea)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem"
}

### battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem"
}

### battle_royale_client_cgf_module.LootSensorComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.LootSensorSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AreaTriggerAccess", 
    "AvatarActivated", 
    "DynamicModelAccess", 
    "LootSensorActivated", 
    "LootSensorDeactivated", 
    "ParticleAccess", 
    "Reactions", 
    "TransparencyTriggerAccess", 
    "_LOOT_SENSOR_PREFAB", 
    "_LootSensorSystem__changeModelMaterial", 
    "_LootSensorSystem__changeParticleProperies", 
    "_LootSensorSystem__onEnter", 
    "_LootSensorSystem__onExit", 
    "_SENSOR_CTRL_MODES", 
    "onAdded", 
    "onAvatarAdded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.LootSensorSystem._LootSensorSystem__changeModelMaterial

- Kind: method
- Signature: (self, model, materialName, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.LootSensorSystem"
}

### battle_royale_client_cgf_module.LootSensorSystem._LootSensorSystem__changeParticleProperies

- Kind: method
- Signature: (self, particle, opacity, emissionRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.LootSensorSystem"
}

### battle_royale_client_cgf_module.LootSensorSystem._LootSensorSystem__onEnter

- Kind: method
- Signature: (self, who, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.LootSensorSystem"
}

### battle_royale_client_cgf_module.LootSensorSystem._LootSensorSystem__onExit

- Kind: method
- Signature: (self, who, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.LootSensorSystem"
}

### battle_royale_client_cgf_module.LootSensorSystem.onAdded

- Kind: method
- Signature: (self, lootSensor, triggerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.LootSensorSystem"
}

### battle_royale_client_cgf_module.LootSensorSystem.onAvatarAdded

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.LootSensorSystem"
}

### battle_royale_client_cgf_module.LootSensorSystem.onRemoved

- Kind: method
- Signature: (self, lootSensor, triggerAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.LootSensorSystem"
}

### battle_royale_client_cgf_module.LootSensorSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.LootSensorSystem"
}

### battle_royale_client_cgf_module.LootTransparencyTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "alphaColor", 
    "alphaEmissionRate", 
    "alphaOpacity", 
    "baseColor", 
    "baseEmissionRate", 
    "baseOpacity", 
    "domain", 
    "editorTitle", 
    "group", 
    "model", 
    "modelMaterial", 
    "particles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.MineFieldSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MineActivated", 
    "MineIterate", 
    "Reactions", 
    "commonUpdate", 
    "destroy", 
    "onMineAdded", 
    "onMineRemoved", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.MineFieldSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.MineFieldSystem"
}

### battle_royale_client_cgf_module.MineFieldSystem.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.MineFieldSystem"
}

### battle_royale_client_cgf_module.MineFieldSystem.onMineAdded

- Kind: method
- Signature: (self, mine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.MineFieldSystem"
}

### battle_royale_client_cgf_module.MineFieldSystem.onMineRemoved

- Kind: method
- Signature: (self, mine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.MineFieldSystem"
}

### battle_royale_client_cgf_module.MineFieldSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.MineFieldSystem"
}

### battle_royale_client_cgf_module.PlaneLootAirdropSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DropPlaneIterate", 
    "ParachuteCargoActivate", 
    "ParachuteCargoDeactivate", 
    "ParachuteCargoIterate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.PlaneLootAirdropSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.PlaneLootAirdropSystem"
}

### battle_royale_client_cgf_module.SelfBuffComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "gunNode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.SelfBuffNodeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "effectPathTemplate", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.SelfBuffSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Reactions", 
    "SelfBuffNodeAccess", 
    "UpgradeDeactivated", 
    "VehicleSelfBuffActivated", 
    "_SelfBuffSystem__guiSessionProvider", 
    "_SelfBuffSystem__launch", 
    "_SelfBuffSystem__setupVFX", 
    "inBattleUpgradeCompleted", 
    "update", 
    "visualizeSelfBuff"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.SelfBuffSystem._SelfBuffSystem__launch

- Kind: method
- Signature: (self, vehicleSelfBuffComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.SelfBuffSystem"
}

### battle_royale_client_cgf_module.SelfBuffSystem._SelfBuffSystem__setupVFX

- Kind: method
- Signature: (self, nodeGO, appearance, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.SelfBuffSystem"
}

### battle_royale_client_cgf_module.SelfBuffSystem.inBattleUpgradeCompleted

- Kind: method
- Signature: (self, vehicleSelfBuffComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.SelfBuffSystem"
}

### battle_royale_client_cgf_module.SelfBuffSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.SelfBuffSystem"
}

### battle_royale_client_cgf_module.SelfBuffSystem.visualizeSelfBuff

- Kind: method
- Signature: (self, vehicleSelfBuffComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.SelfBuffSystem"
}

### battle_royale_client_cgf_module.ShotPassionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "gunNode", 
    "turretNode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.ShotPassionNodeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "effectTemplate", 
    "group", 
    "maxAnimationStage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.ShotPassionSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "Reactions", 
    "ShotPassionAccess", 
    "ShotPassionNodeAccess", 
    "UpgradeDeactivated", 
    "VehicleShotPassionActivated", 
    "_ShotPassionSystem__guiSessionProvider", 
    "_ShotPassionSystem__launch", 
    "_ShotPassionSystem__onEquipmentComponentUpdated", 
    "_ShotPassionSystem__setupPostLoadVFX", 
    "_ShotPassionSystem__setupVFX", 
    "endShotPassion", 
    "getEffectGO", 
    "inBattleUpgradeCompleted", 
    "onMappingUnloaded", 
    "update", 
    "visualizeShotPassion"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.ShotPassionSystem._ShotPassionSystem__launch

- Kind: method
- Signature: (self, vehicleShotPassionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ShotPassionSystem"
}

### battle_royale_client_cgf_module.ShotPassionSystem._ShotPassionSystem__onEquipmentComponentUpdated

- Kind: method
- Signature: (self, _, vehicleID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ShotPassionSystem"
}

### battle_royale_client_cgf_module.ShotPassionSystem._ShotPassionSystem__setupPostLoadVFX

- Kind: method
- Signature: (self, nodeGO, stage, appearance, nodeType, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ShotPassionSystem"
}

### battle_royale_client_cgf_module.ShotPassionSystem._ShotPassionSystem__setupVFX

- Kind: method
- Signature: (self, nodeGO, queue, stage, appearance, nodeType, nodeAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ShotPassionSystem"
}

### battle_royale_client_cgf_module.ShotPassionSystem.endShotPassion

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ShotPassionSystem"
}

### battle_royale_client_cgf_module.ShotPassionSystem.getEffectGO

- Kind: method
- Signature: (self, partGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ShotPassionSystem"
}

### battle_royale_client_cgf_module.ShotPassionSystem.inBattleUpgradeCompleted

- Kind: method
- Signature: (self, shotPassionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ShotPassionSystem"
}

### battle_royale_client_cgf_module.ShotPassionSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ShotPassionSystem"
}

### battle_royale_client_cgf_module.ShotPassionSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ShotPassionSystem"
}

### battle_royale_client_cgf_module.ShotPassionSystem.visualizeShotPassion

- Kind: method
- Signature: (self, shotPassionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ShotPassionSystem"
}

### battle_royale_client_cgf_module.ThunderStrikeSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Reactions", 
    "ThunderLoaderActivated", 
    "ThunderLoaderDeactivated", 
    "ThunderStrikeActivated", 
    "update", 
    "visualizeThunderStrike"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.ThunderStrikeSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ThunderStrikeSystem"
}

### battle_royale_client_cgf_module.ThunderStrikeSystem.visualizeThunderStrike

- Kind: method
- Signature: (self, _, __, go, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.ThunderStrikeSystem"
}

### battle_royale_client_cgf_module.ThunderStrikeVisualizer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "strikePrefab"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_client_cgf_module.VehicleHighlightSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AvatarActivated", 
    "AvatarDeactivated", 
    "Reactions", 
    "onAdded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale_client_cgf_module.VehicleHighlightSystem.onAdded

- Kind: method
- Signature: (self, controlModeStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.VehicleHighlightSystem"
}

### battle_royale_client_cgf_module.VehicleHighlightSystem.onRemoved

- Kind: method
- Signature: (self, controlModeStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.VehicleHighlightSystem"
}

### battle_royale_client_cgf_module.VehicleHighlightSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_client_cgf_module.VehicleHighlightSystem"
}

### battle_royale_client_cgf_module.bonusCapsPredicate

- Kind: function
- Signature: (caps, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale_client_cgf_module.registerModule

- Kind: function
- Signature: (cls)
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

- battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS — DECLARES_METHOD → battle_royale_client_cgf_module.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreAbilityPart — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectArea — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.calculateEquipmentTime (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.createParts (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.findEffectRoots (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.findEquipComp (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.getChildren (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.getEquipment (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.getVehicleAppearance (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.hideHealthGlowEffect (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.inBattleUpgradeCompleted (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.initializeEffect (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.iterParts (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.loadPostEffect (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.onBWComponentAdded (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.onResourcesLoaded (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.onResourcesLoadedAdded (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.scheduleDestroy (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.showHealthGlowEffect (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.spawnCycleAnimation (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.spawnEffect (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.spawnEndAnimation (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.spawnStartAnimation (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem.update (Runtime class dictionary)
- battle_royale_client_cgf_module.AdaptationHealthRestoreEffectSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module.AffectComponentsSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AffectComponentsSystem.update (Runtime class dictionary)
- battle_royale_client_cgf_module.AffectComponentsSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module.AreaAbilityVisualizationSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AreaAbilityVisualizationSystem._AreaAbilityVisualizationSystem__applyScale (Runtime class dictionary)
- battle_royale_client_cgf_module.AreaAbilityVisualizationSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AreaAbilityVisualizationSystem._AreaAbilityVisualizationSystem__resizeVisualizer (Runtime class dictionary)
- battle_royale_client_cgf_module.AreaAbilityVisualizationSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AreaAbilityVisualizationSystem.checkManualRadius (Runtime class dictionary)
- battle_royale_client_cgf_module.AreaAbilityVisualizationSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AreaAbilityVisualizationSystem.resizeHealthRestoreAbilityCircle (Runtime class dictionary)
- battle_royale_client_cgf_module.AreaAbilityVisualizationSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AreaAbilityVisualizationSystem.resizeThunderTransform (Runtime class dictionary)
- battle_royale_client_cgf_module.AreaAbilityVisualizationSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AreaAbilityVisualizationSystem.resizeZonesCircle (Runtime class dictionary)
- battle_royale_client_cgf_module.AreaAbilityVisualizationSystem — DECLARES_METHOD → battle_royale_client_cgf_module.AreaAbilityVisualizationSystem.update (Runtime class dictionary)
- battle_royale_client_cgf_module.AreaAbilityVisualizationSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module.AreaAbilityVisualizer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.BattlegroundSequenceSystem — DECLARES_METHOD → battle_royale_client_cgf_module.BattlegroundSequenceSystem.update (Runtime class dictionary)
- battle_royale_client_cgf_module.BattlegroundSequenceSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module.BerserkerEffectObjectsSystem — DECLARES_METHOD → battle_royale_client_cgf_module.BerserkerEffectObjectsSystem.update (Runtime class dictionary)
- battle_royale_client_cgf_module.BerserkerEffectObjectsSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module.ClientBattleRoyaleAbilitiesModule — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.ClientBattleRoyaleCommonModule — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.ClientBattleRoyaleSteelHunterModule — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.CorrodingShotPreparingComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.CorrodingShotPreparingNodeComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale_client_cgf_module.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__launch (Runtime class dictionary)
- battle_royale_client_cgf_module.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale_client_cgf_module.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__setupVFX (Runtime class dictionary)
- battle_royale_client_cgf_module.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale_client_cgf_module.CorrodingShotPreparingSystem.inBattleUpgradeCompleted (Runtime class dictionary)
- battle_royale_client_cgf_module.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale_client_cgf_module.CorrodingShotPreparingSystem.stopVisualizeAbility (Runtime class dictionary)
- battle_royale_client_cgf_module.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale_client_cgf_module.CorrodingShotPreparingSystem.update (Runtime class dictionary)
- battle_royale_client_cgf_module.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale_client_cgf_module.CorrodingShotPreparingSystem.visualizeAbility (Runtime class dictionary)
- battle_royale_client_cgf_module.CorrodingShotPreparingSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale_client_cgf_module.DeathZoneDrawSystem._DeathZoneDrawSystem__getBoundingBox (Runtime class dictionary)
- battle_royale_client_cgf_module.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale_client_cgf_module.DeathZoneDrawSystem._checkSide (Runtime class dictionary)
- battle_royale_client_cgf_module.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale_client_cgf_module.DeathZoneDrawSystem._drawZones (Runtime class dictionary)
- battle_royale_client_cgf_module.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale_client_cgf_module.DeathZoneDrawSystem._setBoundsVisibility (Runtime class dictionary)
- battle_royale_client_cgf_module.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale_client_cgf_module.DeathZoneDrawSystem._updateZones (Runtime class dictionary)
- battle_royale_client_cgf_module.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale_client_cgf_module.DeathZoneDrawSystem.commonUpdate (Runtime class dictionary)
- battle_royale_client_cgf_module.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale_client_cgf_module.DeathZoneDrawSystem.onMappingLoaded (Runtime class dictionary)
- battle_royale_client_cgf_module.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale_client_cgf_module.DeathZoneDrawSystem.onProcess (Runtime class dictionary)
- battle_royale_client_cgf_module.DeathZoneDrawSystem — DECLARES_METHOD → battle_royale_client_cgf_module.DeathZoneDrawSystem.periodUpdate (Runtime class dictionary)
- battle_royale_client_cgf_module.DeathZoneDrawSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module.DeathZonesModule — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.DynamicObjectsCacheLoaderSystem — DECLARES_METHOD → battle_royale_client_cgf_module.DynamicObjectsCacheLoaderSystem.update (Runtime class dictionary)
- battle_royale_client_cgf_module.DynamicObjectsCacheLoaderSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module.HealthRestoreAbilitySystem — INHERITS → CGF.ISystem (Runtime class __bases__)
- battle_royale_client_cgf_module.InfluenceZoneEquipmentComponent — DECLARES_METHOD → battle_royale_client_cgf_module.InfluenceZoneEquipmentComponent.setupEquipment (Runtime class dictionary)
- battle_royale_client_cgf_module.InfluenceZoneEquipmentComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.InfluenceZoneMultiVisualizer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.InfluenceZoneTerrainArea — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem — DECLARES_METHOD → battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem.onInfluenceZoneSpawn (Runtime class dictionary)
- battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem — DECLARES_METHOD → battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem.terrainAreaDestroy (Runtime class dictionary)
- battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem — DECLARES_METHOD → battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem.terrainAreaInit (Runtime class dictionary)
- battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem — DECLARES_METHOD → battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem.update (Runtime class dictionary)
- battle_royale_client_cgf_module.InfluenceZoneVisualizationSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module.LootSensorComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.LootSensorSystem — DECLARES_METHOD → battle_royale_client_cgf_module.LootSensorSystem._LootSensorSystem__changeModelMaterial (Runtime class dictionary)
- battle_royale_client_cgf_module.LootSensorSystem — DECLARES_METHOD → battle_royale_client_cgf_module.LootSensorSystem._LootSensorSystem__changeParticleProperies (Runtime class dictionary)
- battle_royale_client_cgf_module.LootSensorSystem — DECLARES_METHOD → battle_royale_client_cgf_module.LootSensorSystem._LootSensorSystem__onEnter (Runtime class dictionary)
- battle_royale_client_cgf_module.LootSensorSystem — DECLARES_METHOD → battle_royale_client_cgf_module.LootSensorSystem._LootSensorSystem__onExit (Runtime class dictionary)
- battle_royale_client_cgf_module.LootSensorSystem — DECLARES_METHOD → battle_royale_client_cgf_module.LootSensorSystem.onAdded (Runtime class dictionary)
- battle_royale_client_cgf_module.LootSensorSystem — DECLARES_METHOD → battle_royale_client_cgf_module.LootSensorSystem.onAvatarAdded (Runtime class dictionary)
- battle_royale_client_cgf_module.LootSensorSystem — DECLARES_METHOD → battle_royale_client_cgf_module.LootSensorSystem.onRemoved (Runtime class dictionary)
- battle_royale_client_cgf_module.LootSensorSystem — DECLARES_METHOD → battle_royale_client_cgf_module.LootSensorSystem.update (Runtime class dictionary)
- battle_royale_client_cgf_module.LootSensorSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module.LootTransparencyTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.MineFieldSystem — DECLARES_METHOD → battle_royale_client_cgf_module.MineFieldSystem.commonUpdate (Runtime class dictionary)
- battle_royale_client_cgf_module.MineFieldSystem — DECLARES_METHOD → battle_royale_client_cgf_module.MineFieldSystem.destroy (Runtime class dictionary)
- battle_royale_client_cgf_module.MineFieldSystem — DECLARES_METHOD → battle_royale_client_cgf_module.MineFieldSystem.onMineAdded (Runtime class dictionary)
- battle_royale_client_cgf_module.MineFieldSystem — DECLARES_METHOD → battle_royale_client_cgf_module.MineFieldSystem.onMineRemoved (Runtime class dictionary)
- battle_royale_client_cgf_module.MineFieldSystem — DECLARES_METHOD → battle_royale_client_cgf_module.MineFieldSystem.periodUpdate (Runtime class dictionary)
- battle_royale_client_cgf_module.MineFieldSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module.PlaneLootAirdropSystem — DECLARES_METHOD → battle_royale_client_cgf_module.PlaneLootAirdropSystem.update (Runtime class dictionary)
- battle_royale_client_cgf_module.PlaneLootAirdropSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module.SelfBuffComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.SelfBuffNodeComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.SelfBuffSystem — DECLARES_METHOD → battle_royale_client_cgf_module.SelfBuffSystem._SelfBuffSystem__launch (Runtime class dictionary)
- battle_royale_client_cgf_module.SelfBuffSystem — DECLARES_METHOD → battle_royale_client_cgf_module.SelfBuffSystem._SelfBuffSystem__setupVFX (Runtime class dictionary)
- battle_royale_client_cgf_module.SelfBuffSystem — DECLARES_METHOD → battle_royale_client_cgf_module.SelfBuffSystem.inBattleUpgradeCompleted (Runtime class dictionary)
- battle_royale_client_cgf_module.SelfBuffSystem — DECLARES_METHOD → battle_royale_client_cgf_module.SelfBuffSystem.update (Runtime class dictionary)
- battle_royale_client_cgf_module.SelfBuffSystem — DECLARES_METHOD → battle_royale_client_cgf_module.SelfBuffSystem.visualizeSelfBuff (Runtime class dictionary)
- battle_royale_client_cgf_module.SelfBuffSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module.ShotPassionComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.ShotPassionNodeComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.ShotPassionSystem — DECLARES_METHOD → battle_royale_client_cgf_module.ShotPassionSystem._ShotPassionSystem__launch (Runtime class dictionary)
- battle_royale_client_cgf_module.ShotPassionSystem — DECLARES_METHOD → battle_royale_client_cgf_module.ShotPassionSystem._ShotPassionSystem__onEquipmentComponentUpdated (Runtime class dictionary)
- battle_royale_client_cgf_module.ShotPassionSystem — DECLARES_METHOD → battle_royale_client_cgf_module.ShotPassionSystem._ShotPassionSystem__setupPostLoadVFX (Runtime class dictionary)
- battle_royale_client_cgf_module.ShotPassionSystem — DECLARES_METHOD → battle_royale_client_cgf_module.ShotPassionSystem._ShotPassionSystem__setupVFX (Runtime class dictionary)
- battle_royale_client_cgf_module.ShotPassionSystem — DECLARES_METHOD → battle_royale_client_cgf_module.ShotPassionSystem.endShotPassion (Runtime class dictionary)
- battle_royale_client_cgf_module.ShotPassionSystem — DECLARES_METHOD → battle_royale_client_cgf_module.ShotPassionSystem.getEffectGO (Runtime class dictionary)
- battle_royale_client_cgf_module.ShotPassionSystem — DECLARES_METHOD → battle_royale_client_cgf_module.ShotPassionSystem.inBattleUpgradeCompleted (Runtime class dictionary)
- battle_royale_client_cgf_module.ShotPassionSystem — DECLARES_METHOD → battle_royale_client_cgf_module.ShotPassionSystem.onMappingUnloaded (Runtime class dictionary)
- battle_royale_client_cgf_module.ShotPassionSystem — DECLARES_METHOD → battle_royale_client_cgf_module.ShotPassionSystem.update (Runtime class dictionary)
- battle_royale_client_cgf_module.ShotPassionSystem — DECLARES_METHOD → battle_royale_client_cgf_module.ShotPassionSystem.visualizeShotPassion (Runtime class dictionary)
- battle_royale_client_cgf_module.ShotPassionSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module.ThunderStrikeSystem — DECLARES_METHOD → battle_royale_client_cgf_module.ThunderStrikeSystem.update (Runtime class dictionary)
- battle_royale_client_cgf_module.ThunderStrikeSystem — DECLARES_METHOD → battle_royale_client_cgf_module.ThunderStrikeSystem.visualizeThunderStrike (Runtime class dictionary)
- battle_royale_client_cgf_module.ThunderStrikeSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module.ThunderStrikeVisualizer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale_client_cgf_module.VehicleHighlightSystem — DECLARES_METHOD → battle_royale_client_cgf_module.VehicleHighlightSystem.onAdded (Runtime class dictionary)
- battle_royale_client_cgf_module.VehicleHighlightSystem — DECLARES_METHOD → battle_royale_client_cgf_module.VehicleHighlightSystem.onRemoved (Runtime class dictionary)
- battle_royale_client_cgf_module.VehicleHighlightSystem — DECLARES_METHOD → battle_royale_client_cgf_module.VehicleHighlightSystem.update (Runtime class dictionary)
- battle_royale_client_cgf_module.VehicleHighlightSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale_client_cgf_module — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:14Z | runtime_introspection | Read-only REPL inventory: 133 symbols and 129 relationships.
