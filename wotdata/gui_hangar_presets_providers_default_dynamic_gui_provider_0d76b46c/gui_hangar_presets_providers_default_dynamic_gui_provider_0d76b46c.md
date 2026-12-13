# gui.hangar_presets.providers.default_dynamic_gui_provider runtime API

- Module: gui.hangar_presets.providers.default_dynamic_gui_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:21Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.hangar_presets.providers.default_dynamic_gui_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseHangarDynamicGuiProvider", 
    "DefaultHangarDynamicGuiProvider", 
    "DefaultHangarVehicleMenuHelper", 
    "DefaultLobbyHeaderHelper", 
    "DefaultMissionsGuiHelper", 
    "DefaultPresetsGetter", 
    "DefaultVehicleAutoSearchHelper", 
    "DefaultVehiclePlaylistsGuiHelper", 
    "QUEUE_TYPE"
  ]
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_VEHICLE_AUTO_SEARCH_HELPER", 
    "_VEHICLE_MENU_HELPER", 
    "_VEHICLE_PLAYLISTS_HELPER", 
    "createAllBonusTypes", 
    "getBonusCapsOverrides", 
    "getLobbyHeaderHelper", 
    "getMissionsHelper", 
    "getSuggestedBonusType", 
    "getVehicleAutoSearchHelper", 
    "getVehicleMenuHelper", 
    "getVehiclePlaylistsHelper"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider"
  ]
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.createAllBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getBonusCapsOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getLobbyHeaderHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getMissionsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getSuggestedBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleAutoSearchHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleMenuHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehiclePlaylistsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_PRESETS_GETTER", 
    "_QUEUE_TYPE", 
    "_VEHICLE_AUTO_SEARCH_HELPER", 
    "_VEHICLE_MENU_HELPER", 
    "_VEHICLE_PLAYLISTS_HELPER", 
    "getPresetsGetter"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
  ]
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarVehicleMenuHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getMenuEntries"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_menu_helper.IHangarVehicleMenuHelper"
  ]
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarVehicleMenuHelper.getMenuEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarVehicleMenuHelper"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_IN_SQUAD_TOOLTIP_KEY", 
    "_OUT_SQUAD_TOOLTIP_KEY", 
    "_getCommonFightTooltipData", 
    "_getDisabledFightTooltipData", 
    "_getInSquadTooltipData", 
    "_getLobbyHeaderSuitableTypes", 
    "_getOutSquadTooltipData", 
    "getFightControlTooltipData", 
    "getFooterType", 
    "getHeaderType", 
    "getSquadControlTooltipData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper"
  ]
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper._getCommonFightTooltipData

- Kind: method
- Signature: (cls, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper._getInSquadTooltipData

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, prbValidation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper.getFightControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad, isFightBtnDisabled, isNavigationEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper.getSquadControlTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultMissionsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultMissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultMissionsGuiHelper"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultMissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultMissionsGuiHelper"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultPresetsGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HANGAR_CONTROLS_HELPER", 
    "_QUEST_FLAGS_GETTER"
  ], 
  "bases": [
    "gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter"
  ]
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultVehicleAutoSearchHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getVehiclesLevelsChecker", 
    "itemsCache", 
    "platoonCtrl"
  ], 
  "bases": [
    "gui.prb_control.prb_helpers.IVehicleAutoSearchHelper"
  ]
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultVehicleAutoSearchHelper.getVehiclesLevelsChecker

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultVehicleAutoSearchHelper"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultVehiclePlaylistsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isPlaylistsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper"
  ]
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultVehiclePlaylistsGuiHelper.isPlaylistsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultVehiclePlaylistsGuiHelper"
}

### gui.hangar_presets.providers.default_dynamic_gui_provider.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.createAllBonusTypes (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getBonusCapsOverrides (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleAutoSearchHelper (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider.getVehiclePlaylistsHelper (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.BaseHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.EmptyHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarVehicleMenuHelper — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarVehicleMenuHelper.getMenuEntries (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarVehicleMenuHelper — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_menu_helper.IHangarVehicleMenuHelper (Runtime class __bases__)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper._getCommonFightTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper._getInSquadTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper._getLobbyHeaderSuitableTypes (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper.getFightControlTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper.getSquadControlTooltipData (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.ILobbyHeaderControlsHelper (Runtime class __bases__)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultMissionsGuiHelper — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultMissionsGuiHelper — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultMissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultPresetsGetter — INHERITS → gui.hangar_presets.obsolete.hangar_presets_getters.BasePresetsGetter (Runtime class __bases__)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultVehicleAutoSearchHelper — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultVehicleAutoSearchHelper.getVehiclesLevelsChecker (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultVehicleAutoSearchHelper — INHERITS → gui.prb_control.prb_helpers.IVehicleAutoSearchHelper (Runtime class __bases__)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultVehiclePlaylistsGuiHelper — DECLARES_METHOD → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultVehiclePlaylistsGuiHelper.isPlaylistsSupported (Runtime class dictionary)
- gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultVehiclePlaylistsGuiHelper — INHERITS → gui.impl.lobby.hangar.base.vehicle_playlists_helper.IVehiclePlaylistsGuiHelper (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:21Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 31 relationships.
