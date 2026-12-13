# comp7.gui.impl.lobby.comp7_event_banner runtime API

- Module: comp7.gui.impl.lobby.comp7_event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:59Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.comp7_event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "COMP7_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "COMP7_ENTRY_POINT_ALIAS", 
    "Comp7CoreEventBanner", 
    "Comp7EntryPointTooltip", 
    "Comp7EventBanner", 
    "Comp7SeasonState", 
    "IComp7Controller", 
    "SELECTOR_BATTLE_TYPES", 
    "absolute_import", 
    "dependency", 
    "selectComp7", 
    "weakref"
  ]
}

### comp7.gui.impl.lobby.comp7_event_banner.COMP7_BANNER_FIRST_APPEARANCE_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.comp7_event_banner.COMP7_ENTRY_POINT_ALIAS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_Comp7CoreEventBanner__eventsService", 
    "_Comp7CoreEventBanner__onUpdate", 
    "_accountSettingsTimestampFlag", 
    "_modeController", 
    "_seasonStateClazz", 
    "_selectMode", 
    "_selectorBattleType", 
    "_vehicleLevel", 
    "bannerState", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "isEntryPointAvailable", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._Comp7CoreEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._accountSettingsTimestampFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._selectMode

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._selectorBattleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._vehicleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.isEntryPointAvailable

- Kind: method
- Signature: (modeCtrl=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_Comp7EntryPointTooltip__comp7Controller", 
    "_Comp7EntryPointTooltip__onConfigChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_modeController", 
    "_seasonNameClazz", 
    "_seasonStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.tooltips.entry_point_tooltip.Comp7CoreEntryPointTooltip"
  ]
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._Comp7EntryPointTooltip__onConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "NAME", 
    "_Comp7EventBanner__comp7Controller", 
    "_accountSettingsTimestampFlag", 
    "_modeController", 
    "_seasonStateClazz", 
    "_selectMode", 
    "_selectorBattleType", 
    "borderColor", 
    "createToolTipContent", 
    "isEntryPointAvailable"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
  ]
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._accountSettingsTimestampFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._selectMode

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._selectorBattleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner.isEntryPointAvailable

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

### comp7.gui.impl.lobby.comp7_event_banner.Comp7SeasonState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "END", 
    "ENDSOON", 
    "JUSTSTARTED", 
    "NOTSTARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller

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

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

### comp7.gui.impl.lobby.comp7_event_banner.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.impl.lobby.comp7_event_banner.selectComp7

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

- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._Comp7CoreEventBanner__onUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._selectMode (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.isEntryPointAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.onAppear (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.onClick (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.onDisappear (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._accountSettingsTimestampFlag (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._selectorBattleType (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._vehicleLevel (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.bannerState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.eventEndDate (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.eventStartDate (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.isMode (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.playAppearAnim (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.timerValue (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._Comp7EntryPointTooltip__onConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._seasonNameClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip — INHERITS → comp7_core.gui.impl.lobby.tooltips.entry_point_tooltip.Comp7CoreEntryPointTooltip (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._selectMode (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner.isEntryPointAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._accountSettingsTimestampFlag (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._selectorBattleType (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner.borderColor (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner — INHERITS → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7SeasonState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_event_banner — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:59Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 101 relationships.
