# gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:39Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BattlePassTankCarousel", 
    "Configs", 
    "MapboxCarouselDataProvider", 
    "MapboxCarouselFilter", 
    "MapboxTankCarousel", 
    "absolute_import", 
    "server_settings"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattlePassTankCarousel__onBattlePassSettingsChanged", 
    "_BattlePassTankCarousel__onPointsUpdated", 
    "_BattlePassTankCarousel__onViewLoaded", 
    "_battlePassController", 
    "_dispose", 
    "_getFiltersPopoverAlias", 
    "_populate", 
    "_updateFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onBattlePassSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/tank_carousel.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onPointsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/tank_carousel.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onViewLoaded

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/tank_carousel.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/tank_carousel.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel._getFiltersPopoverAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/tank_carousel.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/tank_carousel.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel._updateFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/tank_carousel.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.Configs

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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxCarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_buildVehicle", 
    "_vehicleComparisonKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.carousel_data_provider.BattlePassCarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxCarouselDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/mapbox/carousel_data_provider.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxCarouselDataProvider._vehicleComparisonKey

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/mapbox/carousel_data_provider.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxTankCarousel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_MapboxTankCarousel__onServerSettingChanged", 
    "_onServerSettingChanged"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxTankCarousel._MapboxTankCarousel__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxTankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxTankCarousel._onServerSettingChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxTankCarousel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "skipVehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/mapbox/tank_carousel.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onBattlePassSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onPointsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel._getFiltersPopoverAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel._updateFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.BattlePassTankCarousel — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxCarouselDataProvider — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.carousel_data_provider.BattlePassCarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxCarouselFilter — INHERITS → gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxTankCarousel._MapboxTankCarousel__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxTankCarousel._onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel.MapboxTankCarousel — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.mapbox.tank_carousel — IMPORTS → helpers.server_settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:39Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 17 relationships.
