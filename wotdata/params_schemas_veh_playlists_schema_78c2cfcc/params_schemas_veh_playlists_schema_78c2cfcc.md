# params_schemas.veh_playlists_schema runtime API

- Module: params_schemas.veh_playlists_schema
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:10Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### params_schemas.veh_playlists_schema

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Configs", 
    "GameParamsSchema", 
    "VehPlaylistsConfigModel", 
    "absolute_import", 
    "d2mfields", 
    "models", 
    "vehPlaylistsConfigSchema"
  ]
}

### params_schemas.veh_playlists_schema.Configs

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

### params_schemas.veh_playlists_schema.GameParamsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_gameParamsKey", 
    "getModel", 
    "gpKey", 
    "readers", 
    "usedInReplay"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### params_schemas.veh_playlists_schema.GameParamsSchema.getModel

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "params_schemas.veh_playlists_schema.GameParamsSchema", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/schema.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### params_schemas.veh_playlists_schema.GameParamsSchema.gpKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "params_schemas.veh_playlists_schema.GameParamsSchema"
}

### params_schemas.veh_playlists_schema.VehPlaylistsConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isVehPlaylistsEnabled"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- params_schemas.veh_playlists_schema.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- params_schemas.veh_playlists_schema.GameParamsSchema — DECLARES_METHOD → params_schemas.veh_playlists_schema.GameParamsSchema.getModel (Runtime class dictionary)
- params_schemas.veh_playlists_schema.GameParamsSchema — DECLARES_PROPERTY → params_schemas.veh_playlists_schema.GameParamsSchema.gpKey (Runtime property descriptor)
- params_schemas.veh_playlists_schema.GameParamsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- params_schemas.veh_playlists_schema.VehPlaylistsConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- params_schemas.veh_playlists_schema — IMPORTS → dict2model.fields (Runtime module namespace reference)
- params_schemas.veh_playlists_schema — IMPORTS → dict2model.models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:10Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 7 relationships.
