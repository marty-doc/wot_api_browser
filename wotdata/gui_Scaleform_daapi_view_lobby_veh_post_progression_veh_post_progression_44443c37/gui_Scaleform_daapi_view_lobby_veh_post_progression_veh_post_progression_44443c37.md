# gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:36:07Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "GUI_ITEM_TYPE", 
    "HANGAR_ALIASES", 
    "IItemsCache", 
    "TOOLTIPS_CONSTANTS", 
    "VehPostProgressionDataProvider", 
    "VehPostProgressionVehicleParams", 
    "VehicleParametersWithHighlightMeta", 
    "VehiclePostProgressionBaseView", 
    "VehiclePostProgressionViewBaseMeta", 
    "absolute_import", 
    "dependency", 
    "g_postProgressionVehicle", 
    "getLobbyStateMachine", 
    "iteritems", 
    "iterkeys", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.CACHE_SYNC_REASON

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ALERT_MESSAGE_BLOCK", 
    "AMMUNITION_PANEL", 
    "AMMUNITION_PANEL_INJECT", 
    "AMMUNITION_SETUP_VIEW_INJECT", 
    "AMMUNITION_SETUP_VIEW_VEHICLE_PARAMS", 
    "BATTLEPASS_TANK_CAROUSEL", 
    "BATTLE_MATTERS_ENTRY_POINT", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CAROUSEL_EVENT_ENTRY_HOLDER", 
    "CHALLENGES_EVENT_BANNER", 
    "CREW_PANEL_INJECT", 
    "EPICBATTLE_TANK_CAROUSEL", 
    "EPIC_PRIME_TIME", 
    "EPIC_WIDGET", 
    "EVENT_BAN_INFO_COMPONENT", 
    "EVENT_COINS_COMPONENT", 
    "EVENT_CREW_BOOSTER_COMPONENT", 
    "EVENT_CREW_HEALING_COMPONENT", 
    "EVENT_QUESTS_COMPONENT", 
    "EVENT_TANK_RENT_COMPONENT", 
    "HE20_EVENT_ENTRY_POINT", 
    "HEADER", 
    "LIVE_OPS_WEB_EVENTS_ENTRY_POINT", 
    "MAPBOX_TANK_CAROUSEL", 
    "PERSONAL_RESERVES_WIDGET_INJECT", 
    "PLAYER_SATISFACTION_WIDGET", 
    "POST_PROGRESSION_CMP_INJECT", 
    "POST_PROGRESSION_INJECT", 
    "POST_PROGRESSION_VEHICLE_PARAMS", 
    "POST_PROGRESSION_VIEW", 
    "PRESTIGE_PROGRESS_WIDGET", 
    "PROGRESSIVE_REWARD_WIDGET", 
    "RANKED_PRIME_TIME", 
    "RANKED_TANK_CAROUSEL", 
    "RANKED_WIDGET", 
    "RESEARCH_PANEL", 
    "RESOURCE_WELL_EVENT_BANNER", 
    "SENIORITY_AWARDS_EVENT_BANNER", 
    "STRONGHOLD_EVENT_BANNER", 
    "TANK_CAROUSEL", 
    "TANK_CAROUSEL_UI", 
    "VEHICLE_PARAMETERS", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_MIXED", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NEGATIVE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NONE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_POSITIVE", 
    "VEH_PARAM_RENDERER_STATE_ADVANCED", 
    "VEH_PARAM_RENDERER_STATE_EXTRA", 
    "VEH_PARAM_RENDERER_STATE_LINE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_BOTTOM", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getComparator", 
    "_getDiffComparator"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionDataProvider._getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/VehicleParameters.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionDataProvider._getDiffComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/VehicleParameters.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createDataProvider", 
    "_getVehicleCache", 
    "onParamClick", 
    "rebuildParams"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleParametersWithHighlightMeta.VehicleParametersWithHighlightMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams._createDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams._getVehicleCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams.onParamClick

- Kind: method
- Signature: (self, paramID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams.rebuildParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehicleParametersWithHighlightMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_showChangesS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehicleParametersWithHighlightMeta.as_showChangesS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehicleParametersWithHighlightMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleParametersWithHighlightMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_PROGRESSION_INJECT_ALIAS", 
    "_VehiclePostProgressionBaseView__createDiffVehicle", 
    "_VehiclePostProgressionBaseView__itemsCache", 
    "_VehiclePostProgressionBaseView__onCustomProgressionState", 
    "_VehiclePostProgressionBaseView__onViewRendered", 
    "_VehiclePostProgressionBaseView__updateCustomVehicle", 
    "_addListeners", 
    "_checkNationChange", 
    "_checkPostProgressionExists", 
    "_dispose", 
    "_getDiffVehicle", 
    "_getModVehicle", 
    "_getVehicle", 
    "_onExit", 
    "_onRegisterFlashComponent", 
    "_onSyncCompleted", 
    "_populate", 
    "_removeListeners", 
    "_updateData", 
    "_updateTitle", 
    "_updateVehicle", 
    "onClose", 
    "registerFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewBaseMeta.VehiclePostProgressionViewBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__createDiffVehicle

- Kind: method
- Signature: (self, prevState, customState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "customState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__onCustomProgressionState

- Kind: method
- Signature: (self, state, needDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "needDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__onViewRendered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__updateCustomVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "isMerge", 
      "needDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._checkNationChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._checkPostProgressionExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._getDiffVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._getModVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._onExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._onSyncCompleted

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._updateTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._updateVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "alias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/veh_post_progression/veh_post_progression_base_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setDataS", 
    "as_setVehicleTitleS", 
    "as_showS", 
    "demountAllPairs", 
    "onClose"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta.as_setDataS

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehiclePostProgressionViewBaseMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta.as_setVehicleTitleS

- Kind: method
- Signature: (self, vo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehiclePostProgressionViewBaseMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta.as_showS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehiclePostProgressionViewBaseMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta.demountAllPairs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehiclePostProgressionViewBaseMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehiclePostProgressionViewBaseMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.getLobbyStateMachine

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
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.iterkeys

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
    "first_line": 318, 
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

- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionDataProvider._getComparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionDataProvider._getDiffComparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionDataProvider — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters._VehParamsDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams._createDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams._getVehicleCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams.onParamClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams.rebuildParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehPostProgressionVehicleParams — INHERITS → gui.Scaleform.daapi.view.meta.VehicleParametersWithHighlightMeta.VehicleParametersWithHighlightMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehicleParametersWithHighlightMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehicleParametersWithHighlightMeta.as_showChangesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehicleParametersWithHighlightMeta — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__createDiffVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__onCustomProgressionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__onViewRendered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._VehiclePostProgressionBaseView__updateCustomVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._checkNationChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._checkPostProgressionExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._getDiffVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._getModVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._onExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._onSyncCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._updateTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView._updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionBaseView — INHERITS → gui.Scaleform.daapi.view.meta.VehiclePostProgressionViewBaseMeta.VehiclePostProgressionViewBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta.as_setVehicleTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta.demountAllPairs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view.VehiclePostProgressionViewBaseMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.veh_post_progression.veh_post_progression_base_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:36:07Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 52 relationships.
