# gui.game_control.seniority_awards_controller runtime API

- Module: gui.game_control.seniority_awards_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:52Z
- Symbols: 331
- Resources: 0

## Runtime symbols

### gui.game_control.seniority_awards_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "CLAIM_REWARD_TIMEOUT", 
    "Configs", 
    "Enum", 
    "Event", 
    "FUNCTIONAL_FLAG", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IEventsCache", 
    "IGlobalListener", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "ISeniorityAwardsController", 
    "NEWBIE_BULLET_BATTLES_COUNT", 
    "NotificationPriorityLevel", 
    "REG_EXP_QUEST_CATEGORY", 
    "REG_EXP_QUEST_TEST_GROUP", 
    "REG_EXP_QUEST_YEAR_TIER", 
    "SELECT_REWARD_TIMEOUT", 
    "SeniorityAwardsConfig", 
    "SeniorityAwardsController", 
    "SystemMessages", 
    "TRAINING_FLAGS", 
    "TYPE_CHECKING", 
    "VehicleSelectionState", 
    "VehiclesForSelectionState", 
    "WDR_CURRENCY", 
    "Waiting", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "logging", 
    "re", 
    "time_utils", 
    "viewitems"
  ]
}

### gui.game_control.seniority_awards_controller.CACHE_SYNC_REASON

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

### gui.game_control.seniority_awards_controller.CLAIM_REWARD_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.seniority_awards_controller.Configs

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

### gui.game_control.seniority_awards_controller.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.seniority_awards_controller.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.game_control.seniority_awards_controller.GUI_ITEM_TYPE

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

### gui.game_control.seniority_awards_controller.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.seniority_awards_controller.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

### gui.game_control.seniority_awards_controller.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService"
}

### gui.game_control.seniority_awards_controller.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IEventsCache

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

### gui.game_control.seniority_awards_controller.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

### gui.game_control.seniority_awards_controller.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

### gui.game_control.seniority_awards_controller.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

### gui.game_control.seniority_awards_controller.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

### gui.game_control.seniority_awards_controller.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache", 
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

### gui.game_control.seniority_awards_controller.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IEventsCache"
}

### gui.game_control.seniority_awards_controller.IGlobalListener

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

### gui.game_control.seniority_awards_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IGlobalListener", 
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

### gui.game_control.seniority_awards_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IGlobalListener", 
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

### gui.game_control.seniority_awards_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IGlobalListener", 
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

### gui.game_control.seniority_awards_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IGlobalListener", 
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

### gui.game_control.seniority_awards_controller.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.seniority_awards_controller.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

### gui.game_control.seniority_awards_controller.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

### gui.game_control.seniority_awards_controller.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

### gui.game_control.seniority_awards_controller.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

### gui.game_control.seniority_awards_controller.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

### gui.game_control.seniority_awards_controller.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

### gui.game_control.seniority_awards_controller.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

### gui.game_control.seniority_awards_controller.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

### gui.game_control.seniority_awards_controller.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

### gui.game_control.seniority_awards_controller.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

### gui.game_control.seniority_awards_controller.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IHangarSpace"
}

### gui.game_control.seniority_awards_controller.IItemsCache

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

### gui.game_control.seniority_awards_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IItemsCache"
}

### gui.game_control.seniority_awards_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IItemsCache", 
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

### gui.game_control.seniority_awards_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IItemsCache", 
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

### gui.game_control.seniority_awards_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IItemsCache"
}

### gui.game_control.seniority_awards_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IItemsCache", 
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

### gui.game_control.seniority_awards_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.IItemsCache", 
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

### gui.game_control.seniority_awards_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.IItemsCache"
}

### gui.game_control.seniority_awards_controller.ILobbyContext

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

### gui.game_control.seniority_awards_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

### gui.game_control.seniority_awards_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext"
}

### gui.game_control.seniority_awards_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ILobbyContext", 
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

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "completedQuests", 
      "regexp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.ISeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.ISeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.NEWBIE_BULLET_BATTLES_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.seniority_awards_controller.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.seniority_awards_controller.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.REG_EXP_QUEST_CATEGORY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.seniority_awards_controller.REG_EXP_QUEST_TEST_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.seniority_awards_controller.REG_EXP_QUEST_YEAR_TIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.seniority_awards_controller.SELECT_REWARD_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "asDict", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.SeniorityAwardsConfig"
  ]
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsConfig.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "_SeniorityAwardsController__c11nService", 
    "_SeniorityAwardsController__cancelClaimTimeout", 
    "_SeniorityAwardsController__clear", 
    "_SeniorityAwardsController__clearCachedValues", 
    "_SeniorityAwardsController__eventsCache", 
    "_SeniorityAwardsController__filterFunc", 
    "_SeniorityAwardsController__hangarSpace", 
    "_SeniorityAwardsController__hasClientTokens", 
    "_SeniorityAwardsController__hideWaiting", 
    "_SeniorityAwardsController__isCustomizationState", 
    "_SeniorityAwardsController__itemsCache", 
    "_SeniorityAwardsController__lobbyContext", 
    "_SeniorityAwardsController__onC11nVisibilityChanged", 
    "_SeniorityAwardsController__onClaimRewardFailed", 
    "_SeniorityAwardsController__onEventsCacheSynced", 
    "_SeniorityAwardsController__onHangarLoaded", 
    "_SeniorityAwardsController__onItemsCacheUpdated", 
    "_SeniorityAwardsController__onSettingsChanged", 
    "_SeniorityAwardsController__onTokensUpdate", 
    "_SeniorityAwardsController__onVehicleSelectionStateChanged", 
    "_SeniorityAwardsController__removeListeners", 
    "_SeniorityAwardsController__scheduleClaimTimeout", 
    "_SeniorityAwardsController__showWaiting", 
    "_SeniorityAwardsController__update", 
    "_SeniorityAwardsController__updateWDRCurrency", 
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "fini", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerStateChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "vehiclesForSelection", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeniorityAwardsController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__cancelClaimTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__clearCachedValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__filterFunc

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__hasClientTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__hideWaiting

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__isCustomizationState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onC11nVisibilityChanged

- Kind: method
- Signature: (self, isInCustomization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInCustomization"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onClaimRewardFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onEventsCacheSynced

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onHangarLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onItemsCacheUpdated

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onTokensUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onVehicleSelectionStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__scheduleClaimTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__showWaiting

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__updateWDRCurrency

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "completedQuests", 
      "regexp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/seniority_awards_controller.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehiclesForSelection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.SeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seniority_awards_controller.SeniorityAwardsController"
}

### gui.game_control.seniority_awards_controller.TRAINING_FLAGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.seniority_awards_controller.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.game_control.seniority_awards_controller.VehicleSelectionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HAS_CLIENT_TOKENS", 
    "RECEIVED", 
    "SELECTION_FAILED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.seniority_awards_controller.VehiclesForSelectionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_CHANGED", 
    "VEHICLES_CHANGED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.seniority_awards_controller.WDR_CURRENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.seniority_awards_controller.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.seniority_awards_controller.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.seniority_awards_controller.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.seniority_awards_controller._logger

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

### gui.game_control.seniority_awards_controller.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.game_control.seniority_awards_controller.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.seniority_awards_controller.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.Enum — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Enum._convert (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.buyItems (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.createCtx (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.fini (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getCtx (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getItems (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getPaints (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getStyles (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.init (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.sellItem (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ICustomizationService — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IEventsCache — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.destroy (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.init (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IHangarSpace.inited (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IHangarSpace.isPremium (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IHangarSpace.space (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IHangarSpace.spaceID (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IHangarSpace.spacePath (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.IItemsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IItemsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IItemsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IItemsCache — DECLARES_METHOD → gui.game_control.seniority_awards_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.ISeniorityAwardsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.NotificationPriorityLevel — DECLARES_METHOD → gui.game_control.seniority_awards_controller.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.SeniorityAwardsConfig — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsConfig.asDict (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsConfig — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsConfig.replace (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsConfig — INHERITS → helpers.server_settings.SeniorityAwardsConfig (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__cancelClaimTimeout (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__clear (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__clearCachedValues (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__filterFunc (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__hasClientTokens (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__hideWaiting (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__isCustomizationState (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onC11nVisibilityChanged (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onClaimRewardFailed (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onEventsCacheSynced (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onHangarLoaded (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onItemsCacheUpdated (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onSettingsChanged (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onTokensUpdate (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__onVehicleSelectionStateChanged (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__removeListeners (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__scheduleClaimTimeout (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__showWaiting (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__update (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController._SeniorityAwardsController__updateWDRCurrency (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.fini (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.onDisconnected (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.onLobbyInited (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.onUnitPlayerRemoved (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_METHOD → gui.game_control.seniority_awards_controller.SeniorityAwardsController.onUnitPlayerStateChanged (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.config (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.vehiclesForSelection (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — DECLARES_PROPERTY → gui.game_control.seniority_awards_controller.SeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.SeniorityAwardsController — INHERITS → skeletons.gui.game_control.ISeniorityAwardsController (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.VehicleSelectionState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.VehiclesForSelectionState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting.cancelCallback (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting.close (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting.getWaiting (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting.getWaitingView (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting.hide (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting.isOpened (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting.isResumeLocked (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting.isSuspended (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting.isVisible (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting.resume (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting.rollback (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting.show (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting.snapshort (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — DECLARES_METHOD → gui.game_control.seniority_awards_controller.Waiting.suspend (Runtime class dictionary)
- gui.game_control.seniority_awards_controller.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.seniority_awards_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.seniority_awards_controller — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.seniority_awards_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.seniority_awards_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.seniority_awards_controller — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.seniority_awards_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.seniority_awards_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_control.seniority_awards_controller — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.seniority_awards_controller — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:52Z | runtime_introspection | Read-only REPL inventory: 331 symbols and 332 relationships.
