# comp7.gui.hangar_presets.comp7_dynamic_gui_provider runtime API

- Module: comp7.gui.hangar_presets.comp7_dynamic_gui_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:31Z
- Symbols: 94
- Resources: 0

## Runtime symbols

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattleModifiers", 
    "Comp7HangarDynamicGuiProvider", 
    "Comp7LobbyHeaderHelper", 
    "Comp7MissionsGuiHelper", 
    "DefaultHangarDynamicGuiProvider", 
    "IComp7Controller", 
    "QUEUE_TYPE", 
    "absolute_import", 
    "dependency", 
    "getComp7BattleModifiers"
  ]
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._BattleModifiers__makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._initFromConfig

- Kind: method
- Signature: (self, config, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.clearConstantsModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.clearVehicleModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.descr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.domain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.get

- Kind: method
- Signature: (self, paramId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getConstantsModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getConstantsOriginal

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getVehicleModification

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getVsePlansByAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.haveDomain

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.haveScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.retrieveDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.scope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_Comp7HangarDynamicGuiProvider__comp7Controller", 
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_QUEUE_TYPE", 
    "getBattleModifiers"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider.getBattleModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7LobbyHeaderHelper__comp7Controller", 
    "_Comp7LobbyHeaderHelper__platoonController", 
    "_getDisabledFightTooltipData", 
    "_getOutSquadTooltipData", 
    "getFooterType", 
    "getHeaderType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper._getOutSquadTooltipData

- Kind: method
- Signature: (cls, prbValidation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper.getHeaderType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper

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
    "gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
  ]
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider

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

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller"
}

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.QUEUE_TYPE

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

### comp7.gui.hangar_presets.comp7_dynamic_gui_provider.getComp7BattleModifiers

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

- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._initFromConfig (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers._initFromDescr (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.descr (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.domain (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.get (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getConstantsModification (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getVehicleModification (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.haveDomain (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.haveScope (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.id (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.retrieveDescr (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers.scope (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — INHERITS → battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.BattleModifiers — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider.getBattleModifiers (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7HangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper._getOutSquadTooltipData (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper.getFooterType (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper.getHeaderType (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7LobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.Comp7MissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.DefaultHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_METHOD → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — DECLARES_PROPERTY → comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.hangar_presets.comp7_dynamic_gui_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:40Z | runtime_introspection | Read-only REPL inventory: 94 symbols and 93 relationships.
