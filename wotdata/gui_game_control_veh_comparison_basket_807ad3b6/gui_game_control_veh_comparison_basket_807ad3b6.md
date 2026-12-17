# gui.game_control.veh_comparison_basket runtime API

- Module: gui.game_control.veh_comparison_basket
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:56Z
- Symbols: 640
- Resources: 0

## Runtime symbols

### gui.game_control.veh_comparison_basket

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "CONFIGURATION_TYPES", 
    "CrewTypes", 
    "EQUIPMENT_TYPES", 
    "Event", 
    "FileLocalCache", 
    "GUI_ITEM_TYPE", 
    "IEpicBattleMetaGameController", 
    "IItemsCache", 
    "ILobbyContext", 
    "ITEM_TYPES", 
    "ITEM_TYPE_NAMES", 
    "IVehicleComparisonBasket", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MAX_VEHICLES_TO_COMPARE_COUNT", 
    "PostProgressionCompletion", 
    "PostProgressionItem", 
    "REQ_CRITERIA", 
    "SM_TYPE", 
    "SoftException", 
    "SystemMessages", 
    "TYPE_CHECKING", 
    "VehComparisonBasket", 
    "Vehicle", 
    "VehicleDescr", 
    "VehicleState", 
    "_COMPARE_INVALID_CRITERIA", 
    "_ChangedData", 
    "_DEF_SHELL_INDEX", 
    "_ErrorNotification", 
    "_VehCmpCache", 
    "_VehCompareData", 
    "_getVehicleEquipment", 
    "_indexCanBePerformed", 
    "_isCmpEpicVehicle", 
    "_makeStrCD", 
    "_operationLocked", 
    "_removeVehicleCamouflages", 
    "absolute_import", 
    "chain", 
    "deepcopy", 
    "dependency", 
    "getCrewSkills", 
    "getInstalledModulesCDs", 
    "getStockCrewSkills", 
    "getValidVehicleCDForNationChange", 
    "getVehicleCriteriaForComparing", 
    "isValidVehicleForComparing", 
    "itervalues", 
    "lrange", 
    "map", 
    "namedtuple", 
    "range", 
    "vehicles"
  ]
}

### gui.game_control.veh_comparison_basket.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.game_control.veh_comparison_basket.CONFIGURATION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BASIC", 
    "CURRENT", 
    "CUSTOM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.veh_comparison_basket.CrewTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "CREW_AVAILABLE_SKILLS", 
    "CURRENT", 
    "SKILL_100", 
    "SKILL_50", 
    "SKILL_75"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.veh_comparison_basket.EQUIPMENT_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

### gui.game_control.veh_comparison_basket.FileLocalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_FileLocalCache__internal", 
    "_buildLocalCachePath", 
    "_getCache", 
    "_io", 
    "_ioEnabled", 
    "_onRead", 
    "_setCache", 
    "clear", 
    "onRead", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.veh_comparison_basket.FileLocalCache._buildLocalCachePath

- Kind: method
- Signature: (self, space, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.FileLocalCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "space", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/local_cache.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.FileLocalCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.FileLocalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/local_cache.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.FileLocalCache._onRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.FileLocalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "src"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/local_cache.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.FileLocalCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.FileLocalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/local_cache.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.FileLocalCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.FileLocalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/local_cache.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.FileLocalCache.read

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.FileLocalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/local_cache.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.FileLocalCache.write

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.FileLocalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/local_cache.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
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

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController"
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IItemsCache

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

### gui.game_control.veh_comparison_basket.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.IItemsCache"
}

### gui.game_control.veh_comparison_basket.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IItemsCache", 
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

### gui.game_control.veh_comparison_basket.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IItemsCache", 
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

### gui.game_control.veh_comparison_basket.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.IItemsCache"
}

### gui.game_control.veh_comparison_basket.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IItemsCache", 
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

### gui.game_control.veh_comparison_basket.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IItemsCache", 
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

### gui.game_control.veh_comparison_basket.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.IItemsCache"
}

### gui.game_control.veh_comparison_basket.ILobbyContext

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

### gui.game_control.veh_comparison_basket.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

### gui.game_control.veh_comparison_basket.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext"
}

### gui.game_control.veh_comparison_basket.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.ILobbyContext", 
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

### gui.game_control.veh_comparison_basket.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCompactDesr", 
      "initParameters"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "index", 
      "vehicle", 
      "crewLvl", 
      "crewSkills", 
      "selectedShellIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "getter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket"
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.veh_comparison_basket.LOG_ERROR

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

### gui.game_control.veh_comparison_basket.LOG_WARNING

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
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.veh_comparison_basket.MAX_VEHICLES_TO_COMPARE_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.veh_comparison_basket.PostProgressionCompletion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EMPTY", 
    "FULL", 
    "PARTIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.veh_comparison_basket.PostProgressionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_PostProgressionItem__buildPostProgressionStep", 
    "_PostProgressionItem__itemsCache", 
    "_PostProgressionItem__postProgressionCtrl", 
    "_PostProgressionItem__state", 
    "_PostProgressionItem__stepsCache", 
    "_PostProgressionItem__tree", 
    "_PostProgressionItem__vehType", 
    "clone", 
    "getActiveModifications", 
    "getCompletion", 
    "getFirstPurchasableStep", 
    "getInstalledMultiIds", 
    "getRawTree", 
    "getState", 
    "getStep", 
    "getVehType", 
    "isActive", 
    "isAvailable", 
    "isDefined", 
    "isDisabled", 
    "isExists", 
    "isFeatureEnabled", 
    "isPrebattleSwitchDisabled", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isSetupSwitchActive", 
    "isVehSkillTree", 
    "itemTypeID", 
    "itemTypeName", 
    "iterOrderedSteps", 
    "iterUnorderedSteps", 
    "setState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.veh_comparison_basket.PostProgressionItem._PostProgressionItem__buildPostProgressionStep

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.getActiveModifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "ignoreDisabled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.getCompletion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.getFirstPurchasableStep

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "balance"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.getInstalledMultiIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.getRawTree

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "implicitCopy"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.getStep

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.getVehType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.isActive

- Kind: method
- Signature: (self, veh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "veh"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.isAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "veh", 
      "unlockOnly"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.isDisabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "veh", 
      "settings", 
      "skipRentalIsOver"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.isExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.isFeatureEnabled

- Kind: method
- Signature: (self, featureName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.isPrebattleSwitchDisabled

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.isRoleSlotActive

- Kind: method
- Signature: (self, veh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "veh"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.isSetupSwitchActive

- Kind: method
- Signature: (self, veh, gID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "veh", 
      "gID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.isVehSkillTree

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem"
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem"
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.iterOrderedSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.iterUnorderedSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.PostProgressionItem.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.veh_comparison_basket.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.game_control.veh_comparison_basket.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_VehComparisonBasket__applyChanges", 
    "_VehComparisonBasket__canBeAdded", 
    "_VehComparisonBasket__disposeCache", 
    "_VehComparisonBasket__disposeHandlers", 
    "_VehComparisonBasket__initHandlers", 
    "_VehComparisonBasket__onCacheResync", 
    "_VehComparisonBasket__onServerSettingChanged", 
    "_VehComparisonBasket__onVehiclesCacheRead", 
    "_VehComparisonBasket__updateInventoryCrewData", 
    "_VehComparisonBasket__updateInventoryData", 
    "_VehComparisonBasket__updateInventoryEquipment", 
    "_VehComparisonBasket__updatePostProgression", 
    "_applyVehiclesFromCache", 
    "_createCache", 
    "_createVehCompareData", 
    "_getVehiclesIterator", 
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "fini", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "itemsCache", 
    "lobbyContext", 
    "maxVehiclesToCompare", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IVehicleComparisonBasket"
  ]
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__applyChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "addedIDXs", 
      "addedCDs", 
      "removedIDXs", 
      "removedCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__canBeAdded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__disposeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 1057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__disposeHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__initHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 929, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__onVehiclesCacheRead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__updateInventoryCrewData

- Kind: method
- Signature: (cls, vehCompareData, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehCompareData", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 1017, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__updateInventoryData

- Kind: method
- Signature: (cls, vehCompareData, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehCompareData", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 1001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__updateInventoryEquipment

- Kind: method
- Signature: (cls, vehCompareData, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehCompareData", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__updatePostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "vehCmpData", 
      "vehicle", 
      "dynSlotType", 
      "progressState"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._applyVehiclesFromCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._createCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._createVehCompareData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "initParameters"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket._getVehiclesIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.addVehicle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.addVehicles

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.applyNewParameters

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 765, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "getter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket"
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket"
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.veh_comparison_basket.VehComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.Vehicle"
}

### gui.game_control.veh_comparison_basket.VehicleDescr

- Kind: function
- Signature: (compactDescr=, typeID=, typeName=, xmlPath=, extData=, forceUpdateAttrs=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "compactDescr", 
      "typeID", 
      "typeName", 
      "xmlPath", 
      "extData", 
      "forceUpdateAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 2928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.veh_comparison_basket.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState._VehicleState__getDefaultFeaturesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState._VehicleState__getDefaultPairsState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState._VehicleState__getDefaultUnlocksState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.addDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.addFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.addUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.clean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "removeUnlocks", 
      "removePairs", 
      "removeFeatures", 
      "removeDisabledSwitches"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.disabledSwitches

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState"
}

### gui.game_control.veh_comparison_basket.VehicleState.features

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState"
}

### gui.game_control.veh_comparison_basket.VehicleState.getDefaultState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.getPair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.hasFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.isResearchedTree

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.isSwitchDisabled

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.isUnlocked

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.pairs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState"
}

### gui.game_control.veh_comparison_basket.VehicleState.removeDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.removeFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.removePair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.removeUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.setPair

- Kind: method
- Signature: (self, stepID, pairTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stepID", 
      "pairTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.toActionCDs

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.toBattleActionCDsPack

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.toRawData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.toggleSwitchLayout

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.VehicleState.unlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.VehicleState"
}

### gui.game_control.veh_comparison_basket._COMPARE_INVALID_CRITERIA

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_protector", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_conditions", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
}

### gui.game_control.veh_comparison_basket._ChangedData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ChangedData(addedIDXs, addedCDs, removedIDXs, removedCDs, isFullChanged)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "addedCDs", 
    "addedIDXs", 
    "isFullChanged", 
    "removedCDs", 
    "removedIDXs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.veh_comparison_basket._ChangedData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._ChangedData", 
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

### gui.game_control.veh_comparison_basket._ChangedData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ChangedData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._ChangedData", 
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

### gui.game_control.veh_comparison_basket._ChangedData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ChangedData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._ChangedData", 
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

### gui.game_control.veh_comparison_basket._ChangedData.addedCDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket._ChangedData"
}

### gui.game_control.veh_comparison_basket._ChangedData.addedIDXs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket._ChangedData"
}

### gui.game_control.veh_comparison_basket._ChangedData.isFullChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket._ChangedData"
}

### gui.game_control.veh_comparison_basket._ChangedData.removedCDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket._ChangedData"
}

### gui.game_control.veh_comparison_basket._ChangedData.removedIDXs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket._ChangedData"
}

### gui.game_control.veh_comparison_basket._DEF_SHELL_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.veh_comparison_basket._ErrorNotification

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCmpCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "VERSION", 
    "_getCache", 
    "_setCache", 
    "clear", 
    "getData"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

### gui.game_control.veh_comparison_basket._VehCmpCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCmpCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCmpCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCmpCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCmpCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCmpCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCmpCache.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCmpCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "_VehCompareData__addBuiltInEquipment", 
    "_VehCompareData__getVehicleType", 
    "clone", 
    "getBattleBooster", 
    "getConfigurationType", 
    "getCrewData", 
    "getDynSlotType", 
    "getEquipment", 
    "getInvBattleBoost", 
    "getInvDynSlotType", 
    "getInvEquipment", 
    "getInvPostProgressionState", 
    "getInvVehStrCD", 
    "getInventoryCrewData", 
    "getInventoryCrewLvl", 
    "getInventoryShellIndex", 
    "getNoEquipmentLayout", 
    "getPostProgressionState", 
    "getSelectedShellIndex", 
    "getStockCrewLvl", 
    "getStockCrewSkills", 
    "getStockEquipment", 
    "getStockVehStrCD", 
    "getVehicleCD", 
    "getVehicleStrCD", 
    "hasBattleBooster", 
    "hasCamouflage", 
    "invHasCamouflage", 
    "isFromCache", 
    "isInInventory", 
    "isRentalOver", 
    "itemsCache", 
    "setBattleBooster", 
    "setCrewData", 
    "setDynSlotType", 
    "setEquipment", 
    "setHasBattleBooster", 
    "setHasCamouflage", 
    "setInvBattleBoost", 
    "setInvDynSlotType", 
    "setInvEquipment", 
    "setInvHasCamouflage", 
    "setInvPostProgressionState", 
    "setInvVehStrCD", 
    "setInventoryCrewData", 
    "setIsInInventory", 
    "setPostProgressionState", 
    "setRentalIsOver", 
    "setSelectedShellIndex", 
    "setVehicleStrCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.veh_comparison_basket._VehCompareData._VehCompareData__addBuiltInEquipment

- Kind: method
- Signature: (self, equipmentIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipmentIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData._VehCompareData__getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getBattleBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getConfigurationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getCrewData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getDynSlotType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getInvBattleBoost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getInvDynSlotType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getInvEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getInvPostProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getInvVehStrCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getInventoryCrewData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getInventoryCrewLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getInventoryShellIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getNoEquipmentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getPostProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getSelectedShellIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getStockCrewLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getStockCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getStockEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getStockVehStrCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getVehicleCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.getVehicleStrCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.hasBattleBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.hasCamouflage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.invHasCamouflage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.isFromCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.isInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.isRentalOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setBattleBooster

- Kind: method
- Signature: (self, battleBooster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleBooster"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setCrewData

- Kind: method
- Signature: (self, crewLvl, skills)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "crewLvl", 
      "skills"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setDynSlotType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setEquipment

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setHasBattleBooster

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setHasCamouflage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setInvBattleBoost

- Kind: method
- Signature: (self, battleBoost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleBoost"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setInvDynSlotType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setInvEquipment

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setInvHasCamouflage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setInvPostProgressionState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setInvVehStrCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setInventoryCrewData

- Kind: method
- Signature: (self, crewLvl, skills)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "crewLvl", 
      "skills"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setIsInInventory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setPostProgressionState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setRentalIsOver

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setSelectedShellIndex

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._VehCompareData.setVehicleStrCD

- Kind: method
- Signature: (self, strCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket._VehCompareData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "strCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._getVehicleEquipment

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._indexCanBePerformed

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._isCmpEpicVehicle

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

### gui.game_control.veh_comparison_basket._makeStrCD

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._operationLocked

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket._removeVehicleCamouflages

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.veh_comparison_basket.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "memo", 
      "_nil"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.getCrewSkills

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.getInstalledModulesCDs

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.getStockCrewSkills

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.getValidVehicleCDForNationChange

- Kind: function
- Signature: (vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/nation_change_helpers/client_nation_change_helper.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.getVehicleCriteriaForComparing

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.isValidVehicleForComparing

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.veh_comparison_basket.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

### gui.game_control.veh_comparison_basket.map

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.veh_comparison_basket.namedtuple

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

### gui.game_control.veh_comparison_basket.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.game_control.veh_comparison_basket.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.veh_comparison_basket.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.veh_comparison_basket.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.range"
}

### gui.game_control.veh_comparison_basket.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.range"
}

### gui.game_control.veh_comparison_basket.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.veh_comparison_basket.range"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.veh_comparison_basket.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.CONFIGURATION_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.CrewTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.FileLocalCache — DECLARES_METHOD → gui.game_control.veh_comparison_basket.FileLocalCache._buildLocalCachePath (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.FileLocalCache — DECLARES_METHOD → gui.game_control.veh_comparison_basket.FileLocalCache._getCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.FileLocalCache — DECLARES_METHOD → gui.game_control.veh_comparison_basket.FileLocalCache._onRead (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.FileLocalCache — DECLARES_METHOD → gui.game_control.veh_comparison_basket.FileLocalCache._setCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.FileLocalCache — DECLARES_METHOD → gui.game_control.veh_comparison_basket.FileLocalCache.clear (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.FileLocalCache — DECLARES_METHOD → gui.game_control.veh_comparison_basket.FileLocalCache.read (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.FileLocalCache — DECLARES_METHOD → gui.game_control.veh_comparison_basket.FileLocalCache.write (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.FileLocalCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.IItemsCache — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IItemsCache — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IItemsCache.init (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IItemsCache — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IItemsCache — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IItemsCache.update (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IItemsCache — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.IItemsCache — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.IItemsCache.items (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.IItemsCache — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_METHOD → gui.game_control.veh_comparison_basket.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.ILobbyContext — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.PostProgressionCompletion — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem._PostProgressionItem__buildPostProgressionStep (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.clone (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.getActiveModifications (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.getCompletion (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.getFirstPurchasableStep (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.getInstalledMultiIds (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.getRawTree (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.getState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.getStep (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.getVehType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.isActive (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.isAvailable (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.isDefined (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.isDisabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.isExists (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.isFeatureEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.isRoleSlotActive (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.isRoleSlotExists (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.isSetupSwitchActive (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.isVehSkillTree (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.iterOrderedSteps (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.iterUnorderedSteps (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_METHOD → gui.game_control.veh_comparison_basket.PostProgressionItem.setState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.PostProgressionItem.itemTypeID (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.PostProgressionItem — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.PostProgressionItem.itemTypeName (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.PostProgressionItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.veh_comparison_basket.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.veh_comparison_basket.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.veh_comparison_basket.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.veh_comparison_basket.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.veh_comparison_basket.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.veh_comparison_basket.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.veh_comparison_basket.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__applyChanges (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__canBeAdded (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__disposeCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__disposeHandlers (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__initHandlers (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__onCacheResync (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__onServerSettingChanged (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__onVehiclesCacheRead (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__updateInventoryCrewData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__updateInventoryData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__updateInventoryEquipment (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._VehComparisonBasket__updatePostProgression (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._applyVehiclesFromCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._createCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._createVehCompareData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket._getVehiclesIterator (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.addVehicle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.addVehicles (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.fini (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.isAvailable (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.isEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.isFull (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.onConnected (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.onDisconnected (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.onLobbyInited (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.onLobbyStarted (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehComparisonBasket.writeCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.VehComparisonBasket.isLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.VehComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.VehComparisonBasket — INHERITS → skeletons.gui.game_control.IVehicleComparisonBasket (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.addFeature (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.addUnlock (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.clean (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.getDefaultState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.getPair (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.hasFeature (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.isEmpty (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.isUnlocked (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.removeFeature (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.removePair (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.removeUnlock (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.setPair (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.toActionCDs (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.toRawData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_METHOD → gui.game_control.veh_comparison_basket.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.VehicleState.features (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.VehicleState.pairs (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.VehicleState — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.VehicleState.unlocks (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.VehicleState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._buildCrew (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._compare (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._getDescriptor (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._getShortInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._mayPurchase (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle._sortByType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.clearCustomState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.copyCrew (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getAnchors (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getCustomState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getMechanics (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getOutfit (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getRentPackage (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getShopIcon (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.hasLockMode (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.hasOutfit (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.hasStyle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.initCrew (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.installPostProgression (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isGroupReady (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.mayPurchase (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.mayRent (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.mayRestore (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.setCustomState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_METHOD → gui.game_control.veh_comparison_basket.Vehicle.setOutfits (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.battleAbilities (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.battleBoosters (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.bonuses (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.buyPrices (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.canSell (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.canTradeIn (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.canTradeOff (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.chassis (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.clanLock (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.compactDescr (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.consumables (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.crew (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.crewIndices (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.discountPercentage (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.engine (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.fuelTank (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.fullDescription (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.groupIDs (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.gun (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.hasConsumables (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.hasCrew (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.hasShells (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.hasTurrets (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.health (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.icon (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.iconContour (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.iconSmall (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.iconUnique (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.invID (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isAlive (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isBroken (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isCollectible (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isCrewFull (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isDisabled (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isElite (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isEvent (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isExternalRent (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isFavorite (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isFullyElite (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isInBattle (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isInUnit (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isModeHidden (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isObserver (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isPremium (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isPurchased (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isRentable (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isRented (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isScout (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isSecret (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isSelected (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isSpecial (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isTelecom (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isUnique (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isWotPlus (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.isXPToTman (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.lastCrew (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.level (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.lock (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.longUserName (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.minRentDuration (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.minRentPrice (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.miscAttrs (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.modelState (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.modules (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.name (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.optDevices (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.outfits (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.postProgression (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.radio (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.rentCompensation (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.rentPackages (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.repairCost (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.restorePrice (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.role (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.roleActions (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.roleLabel (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.searchableUserName (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.settings (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.setupLayouts (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.shells (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.shortUserName (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.tags (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.turret (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.type (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.typeDescr (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.typeUserName (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.unlockedBy (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.userName (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.Vehicle.xp (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.game_control.veh_comparison_basket._ChangedData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._ChangedData._asdict (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._ChangedData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._ChangedData._make (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._ChangedData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._ChangedData._replace (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._ChangedData — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket._ChangedData.addedCDs (Runtime property descriptor)
- gui.game_control.veh_comparison_basket._ChangedData — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket._ChangedData.addedIDXs (Runtime property descriptor)
- gui.game_control.veh_comparison_basket._ChangedData — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket._ChangedData.isFullChanged (Runtime property descriptor)
- gui.game_control.veh_comparison_basket._ChangedData — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket._ChangedData.removedCDs (Runtime property descriptor)
- gui.game_control.veh_comparison_basket._ChangedData — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket._ChangedData.removedIDXs (Runtime property descriptor)
- gui.game_control.veh_comparison_basket._ChangedData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.veh_comparison_basket._VehCmpCache — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCmpCache._getCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCmpCache — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCmpCache._setCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCmpCache — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCmpCache.clear (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCmpCache — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCmpCache.getData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCmpCache — INHERITS → helpers.local_cache.FileLocalCache (Runtime class __bases__)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData._VehCompareData__addBuiltInEquipment (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData._VehCompareData__getVehicleType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.clone (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getBattleBooster (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getConfigurationType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getCrewData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getDynSlotType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getEquipment (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getInvBattleBoost (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getInvDynSlotType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getInvEquipment (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getInvPostProgressionState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getInvVehStrCD (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getInventoryCrewData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getInventoryCrewLvl (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getInventoryShellIndex (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getNoEquipmentLayout (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getPostProgressionState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getSelectedShellIndex (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getStockCrewLvl (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getStockCrewSkills (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getStockEquipment (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getStockVehStrCD (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getVehicleCD (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.getVehicleStrCD (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.hasBattleBooster (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.hasCamouflage (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.invHasCamouflage (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.isFromCache (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.isInInventory (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.isRentalOver (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setBattleBooster (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setCrewData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setDynSlotType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setEquipment (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setHasBattleBooster (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setHasCamouflage (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setInvBattleBoost (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setInvDynSlotType (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setInvEquipment (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setInvHasCamouflage (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setInvPostProgressionState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setInvVehStrCD (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setInventoryCrewData (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setIsInInventory (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setPostProgressionState (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setRentalIsOver (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setSelectedShellIndex (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — DECLARES_METHOD → gui.game_control.veh_comparison_basket._VehCompareData.setVehicleStrCD (Runtime class dictionary)
- gui.game_control.veh_comparison_basket._VehCompareData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.map — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.veh_comparison_basket.range — DECLARES_METHOD → gui.game_control.veh_comparison_basket.range._newrange__getitem_slice (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.range — DECLARES_METHOD → gui.game_control.veh_comparison_basket.range.count (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.range — DECLARES_METHOD → gui.game_control.veh_comparison_basket.range.index (Runtime class dictionary)
- gui.game_control.veh_comparison_basket.range — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.range.start (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.range — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.range.step (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.range — DECLARES_PROPERTY → gui.game_control.veh_comparison_basket.range.stop (Runtime property descriptor)
- gui.game_control.veh_comparison_basket.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.game_control.veh_comparison_basket — EXPOSES_RUNTIME_INSTANCE → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Instance found in module global namespace)
- gui.game_control.veh_comparison_basket — EXPOSES_RUNTIME_INSTANCE → items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.game_control.veh_comparison_basket — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- gui.game_control.veh_comparison_basket — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.veh_comparison_basket — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.veh_comparison_basket — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.veh_comparison_basket — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.veh_comparison_basket — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:56Z | runtime_introspection | Read-only REPL inventory: 640 symbols and 620 relationships.
