# gui.game_control.hero_tank_controller runtime API

- Module: gui.game_control.hero_tank_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:47Z
- Symbols: 159
- Resources: 0

## Runtime symbols

### gui.game_control.hero_tank_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "HeroTankController", 
    "IEventsCache", 
    "IHeroTankController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IS_DEVELOPMENT", 
    "ResMgr", 
    "_ADD_HERO_STEP_NAME", 
    "_HERO_VEHICLES", 
    "_HeroTankInfo", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "first", 
    "iteritems", 
    "logging", 
    "namedtuple", 
    "random", 
    "tankmen", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.game_control.hero_tank_controller.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.hero_tank_controller.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.hero_tank_controller.HeroTankController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_HeroTankController__addActionVehicle", 
    "_HeroTankController__applyActions", 
    "_HeroTankController__createCrew", 
    "_HeroTankController__fullUpdate", 
    "_HeroTankController__onEventsCacheSyncCompleted", 
    "_HeroTankController__onServerSettingsChanged", 
    "_HeroTankController__updateInventoryVehiclesData", 
    "_HeroTankController__updateSettings", 
    "_eventsCache", 
    "fini", 
    "getCurrentFromBoxes", 
    "getCurrentRelatedURL", 
    "getCurrentShopUrl", 
    "getCurrentTankCD", 
    "getCurrentTankCrew", 
    "getCurrentTankStyleId", 
    "getCurrentVehicleName", 
    "getRandomTankCD", 
    "init", 
    "isEnabled", 
    "itemsCache", 
    "lobbyContext", 
    "onAvatarBecomePlayer", 
    "onLobbyStarted", 
    "setDebugTankCD", 
    "setEnabled", 
    "setInteractive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IHeroTankController"
  ]
}

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__addActionVehicle

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__applyActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__createCrew

- Kind: method
- Signature: (self, crewXml, vCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__fullUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__onEventsCacheSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__updateInventoryVehiclesData

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__updateSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.getCurrentFromBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.getCurrentRelatedURL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.getCurrentShopUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.getCurrentTankCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.getCurrentTankCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.getCurrentTankStyleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.getCurrentVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.getRandomTankCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.setDebugTankCD

- Kind: method
- Signature: (self, debugTankCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.setEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.HeroTankController.setInteractive

- Kind: method
- Signature: (self, interactive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.HeroTankController"
}

### gui.game_control.hero_tank_controller.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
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

### gui.game_control.hero_tank_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IEventsCache"
}

### gui.game_control.hero_tank_controller.IHeroTankController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "getCurrentFromBoxes", 
    "getCurrentRelatedURL", 
    "getCurrentShopUrl", 
    "getCurrentTankCD", 
    "getCurrentTankCrew", 
    "getCurrentTankStyleId", 
    "getCurrentVehicleName", 
    "getRandomTankCD", 
    "isEnabled", 
    "onInteractive", 
    "onUpdated", 
    "setDebugTankCD", 
    "setEnabled", 
    "setInteractive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.hero_tank_controller.IHeroTankController.getCurrentFromBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

### gui.game_control.hero_tank_controller.IHeroTankController.getCurrentRelatedURL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

### gui.game_control.hero_tank_controller.IHeroTankController.getCurrentShopUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

### gui.game_control.hero_tank_controller.IHeroTankController.getCurrentTankCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

### gui.game_control.hero_tank_controller.IHeroTankController.getCurrentTankCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

### gui.game_control.hero_tank_controller.IHeroTankController.getCurrentTankStyleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

### gui.game_control.hero_tank_controller.IHeroTankController.getCurrentVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

### gui.game_control.hero_tank_controller.IHeroTankController.getRandomTankCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

### gui.game_control.hero_tank_controller.IHeroTankController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

### gui.game_control.hero_tank_controller.IHeroTankController.setDebugTankCD

- Kind: method
- Signature: (self, debugTankCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

### gui.game_control.hero_tank_controller.IHeroTankController.setEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

### gui.game_control.hero_tank_controller.IHeroTankController.setInteractive

- Kind: method
- Signature: (self, interactive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IHeroTankController"
}

### gui.game_control.hero_tank_controller.IItemsCache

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

### gui.game_control.hero_tank_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IItemsCache"
}

### gui.game_control.hero_tank_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IItemsCache"
}

### gui.game_control.hero_tank_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IItemsCache"
}

### gui.game_control.hero_tank_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IItemsCache"
}

### gui.game_control.hero_tank_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IItemsCache"
}

### gui.game_control.hero_tank_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.IItemsCache"
}

### gui.game_control.hero_tank_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.IItemsCache"
}

### gui.game_control.hero_tank_controller.ILobbyContext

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

### gui.game_control.hero_tank_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller.ILobbyContext"
}

### gui.game_control.hero_tank_controller.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.game_control.hero_tank_controller._ADD_HERO_STEP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.hero_tank_controller._HERO_VEHICLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.hero_tank_controller._HeroTankInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_HeroTankInfo(url, styleID, crew, name, shopUrl, fromBoxes)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "crew", 
    "fromBoxes", 
    "name", 
    "shopUrl", 
    "styleID", 
    "url"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.hero_tank_controller._HeroTankInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

### gui.game_control.hero_tank_controller._HeroTankInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _HeroTankInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

### gui.game_control.hero_tank_controller._HeroTankInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _HeroTankInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

### gui.game_control.hero_tank_controller._HeroTankInfo.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

### gui.game_control.hero_tank_controller._HeroTankInfo.fromBoxes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

### gui.game_control.hero_tank_controller._HeroTankInfo.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

### gui.game_control.hero_tank_controller._HeroTankInfo.shopUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

### gui.game_control.hero_tank_controller._HeroTankInfo.styleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

### gui.game_control.hero_tank_controller._HeroTankInfo.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.hero_tank_controller._HeroTankInfo"
}

### gui.game_control.hero_tank_controller._logger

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

### gui.game_control.hero_tank_controller.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.hero_tank_controller.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.hero_tank_controller.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.hero_tank_controller.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.hero_tank_controller.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.game_control.hero_tank_controller.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.hero_tank_controller.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__addActionVehicle (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__applyActions (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__createCrew (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__fullUpdate (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__onEventsCacheSyncCompleted (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__updateInventoryVehiclesData (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController._HeroTankController__updateSettings (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.fini (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.getCurrentShopUrl (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.getCurrentTankCD (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.getCurrentTankCrew (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.getCurrentVehicleName (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.getRandomTankCD (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.init (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.isEnabled (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.setDebugTankCD (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.setEnabled (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.HeroTankController.setInteractive (Runtime class dictionary)
- gui.game_control.hero_tank_controller.HeroTankController — INHERITS → skeletons.gui.game_control.IHeroTankController (Runtime class __bases__)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.hero_tank_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.hero_tank_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.hero_tank_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.hero_tank_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.hero_tank_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.hero_tank_controller.IHeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.IHeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.IHeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.IHeroTankController.getCurrentShopUrl (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.IHeroTankController.getCurrentTankCD (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.IHeroTankController.getCurrentTankCrew (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.IHeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.IHeroTankController.getCurrentVehicleName (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.IHeroTankController.getRandomTankCD (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.IHeroTankController.isEnabled (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.IHeroTankController.setDebugTankCD (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.IHeroTankController.setEnabled (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController — DECLARES_METHOD → gui.game_control.hero_tank_controller.IHeroTankController.setInteractive (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IHeroTankController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.hero_tank_controller.IItemsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IItemsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IItemsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IItemsCache — DECLARES_METHOD → gui.game_control.hero_tank_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.hero_tank_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.hero_tank_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.hero_tank_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.hero_tank_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.hero_tank_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.hero_tank_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.hero_tank_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.hero_tank_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.hero_tank_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.hero_tank_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.hero_tank_controller._HeroTankInfo — DECLARES_METHOD → gui.game_control.hero_tank_controller._HeroTankInfo._asdict (Runtime class dictionary)
- gui.game_control.hero_tank_controller._HeroTankInfo — DECLARES_METHOD → gui.game_control.hero_tank_controller._HeroTankInfo._make (Runtime class dictionary)
- gui.game_control.hero_tank_controller._HeroTankInfo — DECLARES_METHOD → gui.game_control.hero_tank_controller._HeroTankInfo._replace (Runtime class dictionary)
- gui.game_control.hero_tank_controller._HeroTankInfo — DECLARES_PROPERTY → gui.game_control.hero_tank_controller._HeroTankInfo.crew (Runtime property descriptor)
- gui.game_control.hero_tank_controller._HeroTankInfo — DECLARES_PROPERTY → gui.game_control.hero_tank_controller._HeroTankInfo.fromBoxes (Runtime property descriptor)
- gui.game_control.hero_tank_controller._HeroTankInfo — DECLARES_PROPERTY → gui.game_control.hero_tank_controller._HeroTankInfo.name (Runtime property descriptor)
- gui.game_control.hero_tank_controller._HeroTankInfo — DECLARES_PROPERTY → gui.game_control.hero_tank_controller._HeroTankInfo.shopUrl (Runtime property descriptor)
- gui.game_control.hero_tank_controller._HeroTankInfo — DECLARES_PROPERTY → gui.game_control.hero_tank_controller._HeroTankInfo.styleID (Runtime property descriptor)
- gui.game_control.hero_tank_controller._HeroTankInfo — DECLARES_PROPERTY → gui.game_control.hero_tank_controller._HeroTankInfo.url (Runtime property descriptor)
- gui.game_control.hero_tank_controller._HeroTankInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.hero_tank_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.hero_tank_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.hero_tank_controller — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.game_control.hero_tank_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.hero_tank_controller — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.game_control.hero_tank_controller — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.game_control.hero_tank_controller — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.hero_tank_controller — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:47Z | runtime_introspection | Read-only REPL inventory: 159 symbols and 157 relationships.
