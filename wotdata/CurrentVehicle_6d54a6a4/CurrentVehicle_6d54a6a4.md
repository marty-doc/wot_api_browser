# CurrentVehicle runtime API

- Module: CurrentVehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:54Z
- Symbols: 743
- Resources: 0

## Runtime symbols

### CurrentVehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "AccountSettings", 
    "Area", 
    "BigWorld", 
    "CURRENT_VEHICLE", 
    "CustomizationInvData", 
    "Event", 
    "EventManager", 
    "GUI_ITEM_TYPE", 
    "HeroTankPreviewAppearance", 
    "IBattleRoyaleController", 
    "IBattleRoyaleTournamentController", 
    "ICustomizationService", 
    "IFunRandomController", 
    "IGuiItemsFactory", 
    "IHangarSpace", 
    "IIGRController", 
    "IItemsCache", 
    "IRentalsController", 
    "ItemTags", 
    "LOCKED_OUTFIT", 
    "MENU", 
    "Optional", 
    "PreviewAppearance", 
    "REQ_CRITERIA", 
    "RESTORE_WITH_STYLE", 
    "ROYALE_VEHICLE", 
    "SeasonType", 
    "VEHPREVIEW_CONSTANTS", 
    "Vehicle", 
    "VehicleDescr", 
    "Waiting", 
    "_CachedVehicle", 
    "_CurrentPreviewVehicle", 
    "_CurrentVehicle", 
    "_MODULES_NAMES", 
    "_RegularPreviewAppearance", 
    "absolute_import", 
    "adisp_process", 
    "createState4CurrentVehicle", 
    "dependency", 
    "first", 
    "g_clientUpdateManager", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_tankActiveCamouflage", 
    "getPreviewInstallerProcessor", 
    "getTimeLeftStr", 
    "i18n", 
    "icons", 
    "isAvailableForVehicle", 
    "isPlayerAccount", 
    "pushMessagesFromResult", 
    "viewvalues"
  ]
}

### CurrentVehicle.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CurrentVehicle.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.AccountSettings"
}

### CurrentVehicle.Area

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

### CurrentVehicle.CURRENT_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### CurrentVehicle.CustomizationInvData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DRESSED", 
    "ITEMS", 
    "NOVELTY_DATA", 
    "OUTFITS", 
    "OUTFITS_POOL", 
    "PROGRESSION", 
    "SERIAL_NUMBERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CurrentVehicle.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### CurrentVehicle.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Event"
}

### CurrentVehicle.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CurrentVehicle.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.EventManager"
}

### CurrentVehicle.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.EventManager"
}

### CurrentVehicle.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.EventManager"
}

### CurrentVehicle.GUI_ITEM_TYPE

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

### CurrentVehicle.HeroTankPreviewAppearance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "refreshVehicle", 
    "vehicleEntityID"
  ], 
  "bases": [
    "CurrentVehicle.PreviewAppearance"
  ]
}

### CurrentVehicle.HeroTankPreviewAppearance.refreshVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.HeroTankPreviewAppearance"
}

### CurrentVehicle.HeroTankPreviewAppearance.vehicleEntityID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.HeroTankPreviewAppearance"
}

### CurrentVehicle.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### CurrentVehicle.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleController"
}

### CurrentVehicle.IBattleRoyaleTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "getParticipants", 
    "getSelectedToken", 
    "getTokens", 
    "isAvailable", 
    "isSelected", 
    "join", 
    "leave", 
    "leaveBattleRoyaleTournament", 
    "leaveCurrentAndJoinToAnotherTournament", 
    "notReady", 
    "onSelectBattleRoyaleTournament", 
    "onUpdatedParticipants", 
    "ready", 
    "resetReady", 
    "selectBattleRoyaleTournament", 
    "updateParticipants"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### CurrentVehicle.IBattleRoyaleTournamentController.getParticipants

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleTournamentController"
}

### CurrentVehicle.IBattleRoyaleTournamentController.getSelectedToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleTournamentController"
}

### CurrentVehicle.IBattleRoyaleTournamentController.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleTournamentController"
}

### CurrentVehicle.IBattleRoyaleTournamentController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleTournamentController"
}

### CurrentVehicle.IBattleRoyaleTournamentController.isSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleTournamentController"
}

### CurrentVehicle.IBattleRoyaleTournamentController.join

- Kind: method
- Signature: (self, tokenStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleTournamentController"
}

### CurrentVehicle.IBattleRoyaleTournamentController.leave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleTournamentController"
}

### CurrentVehicle.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleTournamentController"
}

### CurrentVehicle.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Kind: method
- Signature: (self, tournamentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleTournamentController"
}

### CurrentVehicle.IBattleRoyaleTournamentController.notReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleTournamentController"
}

### CurrentVehicle.IBattleRoyaleTournamentController.ready

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleTournamentController"
}

### CurrentVehicle.IBattleRoyaleTournamentController.resetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleTournamentController"
}

### CurrentVehicle.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleTournamentController"
}

### CurrentVehicle.IBattleRoyaleTournamentController.updateParticipants

- Kind: method
- Signature: (self, participants)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IBattleRoyaleTournamentController"
}

### CurrentVehicle.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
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

### CurrentVehicle.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.ICustomizationService"
}

### CurrentVehicle.IFunRandomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### CurrentVehicle.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IFunRandomController"
}

### CurrentVehicle.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IFunRandomController"
}

### CurrentVehicle.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IFunRandomController"
}

### CurrentVehicle.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IFunRandomController"
}

### CurrentVehicle.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IFunRandomController"
}

### CurrentVehicle.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IFunRandomController"
}

### CurrentVehicle.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IFunRandomController"
}

### CurrentVehicle.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IFunRandomController"
}

### CurrentVehicle.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IFunRandomController"
}

### CurrentVehicle.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IFunRandomController"
}

### CurrentVehicle.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IFunRandomController"
}

### CurrentVehicle.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IFunRandomController"
}

### CurrentVehicle.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IFunRandomController"
}

### CurrentVehicle.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CurrentVehicle.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IGuiItemsFactory"
}

### CurrentVehicle.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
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

### CurrentVehicle.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IHangarSpace"
}

### CurrentVehicle.IIGRController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### CurrentVehicle.IIGRController.getRoomType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IIGRController"
}

### CurrentVehicle.IIGRController.getXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IIGRController"
}

### CurrentVehicle.IItemsCache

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

### CurrentVehicle.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IItemsCache"
}

### CurrentVehicle.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IItemsCache"
}

### CurrentVehicle.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IItemsCache"
}

### CurrentVehicle.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IItemsCache"
}

### CurrentVehicle.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IItemsCache"
}

### CurrentVehicle.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IItemsCache"
}

### CurrentVehicle.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.IItemsCache"
}

### CurrentVehicle.IRentalsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### CurrentVehicle.IRentalsController.filterRentPackages

- Kind: method
- Signature: (self, rentPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IRentalsController"
}

### CurrentVehicle.IRentalsController.getRentPackagesInfo

- Kind: method
- Signature: (self, rentPrices, currentRentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IRentalsController"
}

### CurrentVehicle.IRentalsController.getRentPriceOfPackage

- Kind: method
- Signature: (self, vehicle, rentType, packageID, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.IRentalsController"
}

### CurrentVehicle.ItemTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_NATIONAL_EMBLEM", 
    "BATTLE_EFFECT", 
    "DIM", 
    "DISABLE_VERTICAL_MIRROR", 
    "FULL_RGB", 
    "HIDDEN_IN_UI", 
    "HIDE_IF_INCOMPATIBLE", 
    "IGR", 
    "IS_3D", 
    "LOCKED_ON_VEHICLE", 
    "NATIONAL_EMBLEM", 
    "ONLY_VERTICAL_MIRROR", 
    "PREMIUM_IGR", 
    "PROGRESSION_REQUIRED", 
    "PROGRESSION_REWIND_ENABLED", 
    "QUESTS_PROGRESSION", 
    "RARE", 
    "SHOW_DISABLED", 
    "STYLE_ONLY", 
    "STYLE_PROGRESSION", 
    "STYLE_SERIAL_NUMBER", 
    "VEHICLE_BOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CurrentVehicle.LOCKED_OUTFIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### CurrentVehicle.MENU

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER

### CurrentVehicle.MENU.boosterBonusLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.boosterDescriptionBVTLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.boosterDescriptionLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.boosterInfluenceLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.boosterLimitLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.boosterQualityLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.boosterTypeLocale

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.browser_customtitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.classesShort

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.contextmenu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.cst_item_ctx_menu

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.datetime_months

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.datetime_months_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.datetime_months_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.datetime_weekdays_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.datetime_weekdays_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.denunciation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.getNationTreeTitle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.hangarHeaderBattleQuestsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.hangarHeaderMapboxProgressionLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.hangarHeaderPersonalMissionsLabel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.header_level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.header_vehicletype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.header_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.internetProviderName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.internetProviderTariff

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.levels

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.levels_roman

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.loading_battletypes

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.loading_battletypes_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.moduleinfo_compatible

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.nations

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.tank_params

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.tankcarousel_vehiclestates

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.MENU.tankmen

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.MENU"
}

### CurrentVehicle.PreviewAppearance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "refreshVehicle", 
    "vehicleEntityID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CurrentVehicle.PreviewAppearance.refreshVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.PreviewAppearance"
}

### CurrentVehicle.PreviewAppearance.vehicleEntityID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.PreviewAppearance"
}

### CurrentVehicle.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### CurrentVehicle.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.REQ_CRITERIA"
}

### CurrentVehicle.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.REQ_CRITERIA"
}

### CurrentVehicle.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.REQ_CRITERIA"
}

### CurrentVehicle.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.REQ_CRITERIA"
}

### CurrentVehicle.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.REQ_CRITERIA"
}

### CurrentVehicle.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.REQ_CRITERIA"
}

### CurrentVehicle.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.REQ_CRITERIA"
}

### CurrentVehicle.RESTORE_WITH_STYLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### CurrentVehicle.ROYALE_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### CurrentVehicle.SeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CurrentVehicle.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.SeasonType"
}

### CurrentVehicle.VEHPREVIEW_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CurrentVehicle.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 350, 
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

### CurrentVehicle.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle.Vehicle"
}

### CurrentVehicle.VehicleDescr

- Kind: function
- Signature: (compactDescr=, typeID=, typeName=, xmlPath=, extData=, forceUpdateAttrs=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CurrentVehicle.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### CurrentVehicle.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle.Waiting"
}

### CurrentVehicle._CachedVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_addListeners", 
    "_changeDone", 
    "_clearChangeCallback", 
    "_onInventoryUpdate", 
    "_onPostProgressionUpdate", 
    "_onSyncCompleted", 
    "_removeListeners", 
    "_selectVehicle", 
    "_setChangeCallback", 
    "destroy", 
    "hangarSpace", 
    "init", 
    "intCD", 
    "invID", 
    "isCollectible", 
    "isPresent", 
    "item", 
    "itemsCache", 
    "refreshModel", 
    "selectNoVehicle", 
    "selectVehicle", 
    "updateVehicleDescriptorInModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CurrentVehicle._CachedVehicle._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle._changeDone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle._clearChangeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle._onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle._onPostProgressionUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle._onSyncCompleted

- Kind: method
- Signature: (self, _, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle._selectVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle._setChangeCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle.isCollectible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle.isPresent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle.item

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle.refreshModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle.selectNoVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle.selectVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CachedVehicle.updateVehicleDescriptorInModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CachedVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_CurrentPreviewVehicle__getPreviewOutfitByStyle", 
    "_CurrentPreviewVehicle__getPreviewVehicle", 
    "_CurrentPreviewVehicle__isNeedToRefreshVehicle", 
    "_CurrentPreviewVehicle__makePreviewVehicleFromStrCD", 
    "_addListeners", 
    "_applyCamouflageTTC", 
    "_c11nService", 
    "_itemsFactory", 
    "_onInventoryUpdate", 
    "_onPostProgressionUpdate", 
    "_onUpdateUnlocks", 
    "_selectVehicle", 
    "defaultItem", 
    "destroy", 
    "getVehiclePreviewType", 
    "hasModulesToSelect", 
    "init", 
    "installComponent", 
    "intCD", 
    "invID", 
    "isHeroTank", 
    "isModified", 
    "isPostProgressionExists", 
    "item", 
    "previewCamouflage", 
    "previewStyle", 
    "refreshModel", 
    "resetAppearance", 
    "selectHeroTank", 
    "selectNoVehicle", 
    "selectVehicle", 
    "updateVehicleDescriptorInModel", 
    "vehicleEntityID"
  ], 
  "bases": [
    "CurrentVehicle._CachedVehicle"
  ]
}

### CurrentVehicle._CurrentPreviewVehicle._CurrentPreviewVehicle__getPreviewOutfitByStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle._CurrentPreviewVehicle__getPreviewVehicle

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle._CurrentPreviewVehicle__isNeedToRefreshVehicle

- Kind: method
- Signature: (self, vehicleCD, style, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle._CurrentPreviewVehicle__makePreviewVehicleFromStrCD

- Kind: method
- Signature: (self, vehicleCD, vehicleStrCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle._applyCamouflageTTC

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle._onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle._onPostProgressionUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle._onUpdateUnlocks

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle._selectVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.defaultItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.getVehiclePreviewType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.installComponent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.isHeroTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.isModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.isPostProgressionExists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.item

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.previewCamouflage

- Kind: method
- Signature: (self, camouflage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.previewStyle

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.refreshModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.resetAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.selectHeroTank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.selectNoVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.selectVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.updateVehicleDescriptorInModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentPreviewVehicle.vehicleEntityID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle._CurrentVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "_CurrentVehicle__checkPrebattleLockedVehicle", 
    "_CurrentVehicle__isVehicleSuitable", 
    "_CurrentVehicle__updateBattleRoyaleData", 
    "_addListeners", 
    "_onInventoryUpdate", 
    "_onPostProgressionUpdate", 
    "_removeListeners", 
    "_selectVehicle", 
    "battleRoyaleController", 
    "battleRoyaleTounamentController", 
    "destroy", 
    "funRandomController", 
    "getDossier", 
    "getHangarMessage", 
    "getViewState", 
    "hasCrew", 
    "igrCtrl", 
    "init", 
    "intCD", 
    "invID", 
    "isAlive", 
    "isAutoEquipFull", 
    "isAutoLoadFull", 
    "isAwaitingBattle", 
    "isBroken", 
    "isClanLock", 
    "isCrewFull", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledInPremIGR", 
    "isDisabledInRent", 
    "isDisabledInRoaming", 
    "isEasyTankEquipEnabled", 
    "isEquipmentLocked", 
    "isEvent", 
    "isGroupReady", 
    "isInBattle", 
    "isInHangar", 
    "isInPrebattle", 
    "isLocked", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPremiumIGR", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isRotationGroupLocked", 
    "isTelecom", 
    "isUnsuitableToQueue", 
    "isWotPlus", 
    "item", 
    "onIgrTypeChanged", 
    "onLocksUpdate", 
    "onRentChange", 
    "onRotationUpdate", 
    "refreshModel", 
    "rentals", 
    "selectGuiVehicle", 
    "selectNoVehicle", 
    "selectVehicle", 
    "selectVehicleByCD", 
    "strCD", 
    "updateVehicleDescriptorInModel"
  ], 
  "bases": [
    "CurrentVehicle._CachedVehicle"
  ]
}

### CurrentVehicle._CurrentVehicle._CurrentVehicle__checkPrebattleLockedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle._CurrentVehicle__isVehicleSuitable

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle._CurrentVehicle__updateBattleRoyaleData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle._onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle._onPostProgressionUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle._selectVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.getDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.getHangarMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.getViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.hasCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isAwaitingBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isBroken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isClanLock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isCrewFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isDisabledInPremIGR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isDisabledInRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isDisabledInRoaming

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isEasyTankEquipEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isEquipmentLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isInBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isInPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isOnlyForBattleRoyaleBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isOnlyForComp7Battles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isOnlyForEpicBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isOnlyForEventBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isOptionalDevicesLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isOutfitLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isPremiumIGR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isReadyToFight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isReadyToPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isRotationGroupLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isTelecom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isUnsuitableToQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.isWotPlus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.item

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.onIgrTypeChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.onLocksUpdate

- Kind: method
- Signature: (self, locksDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.onRentChange

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.onRotationUpdate

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.refreshModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.selectGuiVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.selectNoVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.selectVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.selectVehicleByCD

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.strCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._CurrentVehicle.updateVehicleDescriptorInModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle._RegularPreviewAppearance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "hangarSpace", 
    "refreshVehicle", 
    "vehicleEntityID"
  ], 
  "bases": [
    "CurrentVehicle.PreviewAppearance"
  ]
}

### CurrentVehicle._RegularPreviewAppearance.refreshVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CurrentVehicle._RegularPreviewAppearance"
}

### CurrentVehicle._RegularPreviewAppearance.vehicleEntityID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CurrentVehicle._RegularPreviewAppearance"
}

### CurrentVehicle.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CurrentVehicle.createState4CurrentVehicle

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CurrentVehicle.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CurrentVehicle.g_clientUpdateManager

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

### CurrentVehicle.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### CurrentVehicle.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### CurrentVehicle.g_tankActiveCamouflage

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_vehTypeDescrToSeason", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.active_vehicle.ActiveVehicleSeasonType"
}

### CurrentVehicle.getPreviewInstallerProcessor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CurrentVehicle.getTimeLeftStr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CurrentVehicle.isAvailableForVehicle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CurrentVehicle.isPlayerAccount

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CurrentVehicle.pushMessagesFromResult

- Kind: function
- Signature: (resultMsg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CurrentVehicle.viewvalues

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

- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings._getValue (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings._readSection (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings._readUserSection (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings._setValue (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.clearCache (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.clearVersionedRules (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.completeVersionedRules (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.convert (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getBattleHints (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getCounters (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getFavorites (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getFilter (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getFilterDefault (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getFilterDefaults (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getManualData (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getNewbieHints (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getNotificationDefault (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getNotifications (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getSessionSettings (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getSettings (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getSettingsDefault (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getUIFlag (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.isCleanPC (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.rebindKey (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.setBattleHints (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.setCounters (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.setFavorites (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.setFilter (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.setManualData (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.setNewbieHints (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.setNotifications (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.setSessionSettings (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.setSettings (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.setUIFlag (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- CurrentVehicle.AccountSettings — DECLARES_METHOD → CurrentVehicle.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- CurrentVehicle.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- CurrentVehicle.Area — INHERITS → vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- CurrentVehicle.CustomizationInvData — INHERITS → __builtin__.object (Runtime class __bases__)
- CurrentVehicle.EventManager — DECLARES_METHOD → CurrentVehicle.EventManager.clear (Runtime class dictionary)
- CurrentVehicle.EventManager — DECLARES_METHOD → CurrentVehicle.EventManager.register (Runtime class dictionary)
- CurrentVehicle.EventManager — DECLARES_PROPERTY → CurrentVehicle.EventManager.hasAnyListener (Runtime property descriptor)
- CurrentVehicle.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- CurrentVehicle.Event — DECLARES_METHOD → CurrentVehicle.Event.clear (Runtime class dictionary)
- CurrentVehicle.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- CurrentVehicle.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- CurrentVehicle.HeroTankPreviewAppearance — DECLARES_METHOD → CurrentVehicle.HeroTankPreviewAppearance.refreshVehicle (Runtime class dictionary)
- CurrentVehicle.HeroTankPreviewAppearance — DECLARES_PROPERTY → CurrentVehicle.HeroTankPreviewAppearance.vehicleEntityID (Runtime property descriptor)
- CurrentVehicle.HeroTankPreviewAppearance — INHERITS → CurrentVehicle.PreviewAppearance (Runtime class __bases__)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.fightClick (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getModeState (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getQuests (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getStats (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.isActive (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleController — DECLARES_PROPERTY → CurrentVehicle.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- CurrentVehicle.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- CurrentVehicle.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- CurrentVehicle.IBattleRoyaleTournamentController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController — DECLARES_METHOD → CurrentVehicle.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- CurrentVehicle.IBattleRoyaleTournamentController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.buyItems (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.closeCustomization (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.createCtx (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.destroyCtx (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.fini (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getAnchorParams (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getCamouflages (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getCtx (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getHightlighter (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getItemByCD (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getItemByID (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getItems (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getPaints (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getSelectionMode (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getStyles (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.highlightRegions (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.init (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.isRegionSelected (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.resetHighlighting (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.selectRegions (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.sellItem (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.setDOFenabled (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.setDOFparams (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.showCustomization (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.startHighlighter (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.stopHighlighter (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_METHOD → CurrentVehicle.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- CurrentVehicle.ICustomizationService — DECLARES_PROPERTY → CurrentVehicle.ICustomizationService.isOver3dScene (Runtime property descriptor)
- CurrentVehicle.ICustomizationService — DECLARES_PROPERTY → CurrentVehicle.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- CurrentVehicle.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- CurrentVehicle.IFunRandomController — DECLARES_METHOD → CurrentVehicle.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- CurrentVehicle.IFunRandomController — DECLARES_METHOD → CurrentVehicle.IFunRandomController.getSettings (Runtime class dictionary)
- CurrentVehicle.IFunRandomController — DECLARES_METHOD → CurrentVehicle.IFunRandomController.isEnabled (Runtime class dictionary)
- CurrentVehicle.IFunRandomController — DECLARES_METHOD → CurrentVehicle.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- CurrentVehicle.IFunRandomController — DECLARES_METHOD → CurrentVehicle.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- CurrentVehicle.IFunRandomController — DECLARES_METHOD → CurrentVehicle.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- CurrentVehicle.IFunRandomController — DECLARES_METHOD → CurrentVehicle.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- CurrentVehicle.IFunRandomController — DECLARES_PROPERTY → CurrentVehicle.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- CurrentVehicle.IFunRandomController — DECLARES_PROPERTY → CurrentVehicle.IFunRandomController.notifications (Runtime property descriptor)
- CurrentVehicle.IFunRandomController — DECLARES_PROPERTY → CurrentVehicle.IFunRandomController.progressions (Runtime property descriptor)
- CurrentVehicle.IFunRandomController — DECLARES_PROPERTY → CurrentVehicle.IFunRandomController.subModesHolder (Runtime property descriptor)
- CurrentVehicle.IFunRandomController — DECLARES_PROPERTY → CurrentVehicle.IFunRandomController.subModesInfo (Runtime property descriptor)
- CurrentVehicle.IFunRandomController — DECLARES_PROPERTY → CurrentVehicle.IFunRandomController.subscription (Runtime property descriptor)
- CurrentVehicle.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.clear (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createBadge (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createShell (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createTankman (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — DECLARES_METHOD → CurrentVehicle.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- CurrentVehicle.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.destroy (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.getAnchorParams (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.init (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.refreshSpace (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.removeVehicle (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.spaceLoading (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.updateVehicle (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_METHOD → CurrentVehicle.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- CurrentVehicle.IHangarSpace — DECLARES_PROPERTY → CurrentVehicle.IHangarSpace.inited (Runtime property descriptor)
- CurrentVehicle.IHangarSpace — DECLARES_PROPERTY → CurrentVehicle.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- CurrentVehicle.IHangarSpace — DECLARES_PROPERTY → CurrentVehicle.IHangarSpace.isModelLoaded (Runtime property descriptor)
- CurrentVehicle.IHangarSpace — DECLARES_PROPERTY → CurrentVehicle.IHangarSpace.isPremium (Runtime property descriptor)
- CurrentVehicle.IHangarSpace — DECLARES_PROPERTY → CurrentVehicle.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- CurrentVehicle.IHangarSpace — DECLARES_PROPERTY → CurrentVehicle.IHangarSpace.space (Runtime property descriptor)
- CurrentVehicle.IHangarSpace — DECLARES_PROPERTY → CurrentVehicle.IHangarSpace.spaceID (Runtime property descriptor)
- CurrentVehicle.IHangarSpace — DECLARES_PROPERTY → CurrentVehicle.IHangarSpace.spaceInited (Runtime property descriptor)
- CurrentVehicle.IHangarSpace — DECLARES_PROPERTY → CurrentVehicle.IHangarSpace.spacePath (Runtime property descriptor)
- CurrentVehicle.IHangarSpace — DECLARES_PROPERTY → CurrentVehicle.IHangarSpace.videoCameraController (Runtime property descriptor)
- CurrentVehicle.IHangarSpace — DECLARES_PROPERTY → CurrentVehicle.IHangarSpace.visibilityMask (Runtime property descriptor)
- CurrentVehicle.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- CurrentVehicle.IIGRController — DECLARES_METHOD → CurrentVehicle.IIGRController.getRoomType (Runtime class dictionary)
- CurrentVehicle.IIGRController — DECLARES_METHOD → CurrentVehicle.IIGRController.getXPFactor (Runtime class dictionary)
- CurrentVehicle.IIGRController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- CurrentVehicle.IItemsCache — DECLARES_METHOD → CurrentVehicle.IItemsCache.fini (Runtime class dictionary)
- CurrentVehicle.IItemsCache — DECLARES_METHOD → CurrentVehicle.IItemsCache.init (Runtime class dictionary)
- CurrentVehicle.IItemsCache — DECLARES_METHOD → CurrentVehicle.IItemsCache.onDisconnected (Runtime class dictionary)
- CurrentVehicle.IItemsCache — DECLARES_METHOD → CurrentVehicle.IItemsCache.update (Runtime class dictionary)
- CurrentVehicle.IItemsCache — DECLARES_PROPERTY → CurrentVehicle.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- CurrentVehicle.IItemsCache — DECLARES_PROPERTY → CurrentVehicle.IItemsCache.items (Runtime property descriptor)
- CurrentVehicle.IItemsCache — DECLARES_PROPERTY → CurrentVehicle.IItemsCache.waitForSync (Runtime property descriptor)
- CurrentVehicle.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- CurrentVehicle.IRentalsController — DECLARES_METHOD → CurrentVehicle.IRentalsController.filterRentPackages (Runtime class dictionary)
- CurrentVehicle.IRentalsController — DECLARES_METHOD → CurrentVehicle.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- CurrentVehicle.IRentalsController — DECLARES_METHOD → CurrentVehicle.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- CurrentVehicle.IRentalsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- CurrentVehicle.ItemTags — INHERITS → __builtin__.object (Runtime class __bases__)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.boosterBonusLocale (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.boosterDescriptionLocale (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.boosterInfluenceLocale (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.boosterLimitLocale (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.boosterQualityLocale (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.boosterTypeLocale (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.browser_customtitle (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.classesShort (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.contextmenu (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.cst_item_ctx_menu (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.datetime_months (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.datetime_months_full (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.datetime_months_short (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.datetime_weekdays_full (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.datetime_weekdays_short (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.denunciation (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.getNationTreeTitle (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.header_level (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.header_vehicletype (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.header_vehicletype_elite (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.internetProviderName (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.internetProviderTariff (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.levels (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.levels_roman (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.loading_battletypes (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.loading_battletypes_desc (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.moduleinfo_compatible (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.nations (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.tank_params (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- CurrentVehicle.MENU — DECLARES_METHOD → CurrentVehicle.MENU.tankmen (Runtime class dictionary)
- CurrentVehicle.MENU — INHERITS → __builtin__.object (Runtime class __bases__)
- CurrentVehicle.PreviewAppearance — DECLARES_METHOD → CurrentVehicle.PreviewAppearance.refreshVehicle (Runtime class dictionary)
- CurrentVehicle.PreviewAppearance — DECLARES_PROPERTY → CurrentVehicle.PreviewAppearance.vehicleEntityID (Runtime property descriptor)
- CurrentVehicle.PreviewAppearance — INHERITS → __builtin__.object (Runtime class __bases__)
- CurrentVehicle.REQ_CRITERIA — DECLARES_METHOD → CurrentVehicle.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA — DECLARES_METHOD → CurrentVehicle.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA — DECLARES_METHOD → CurrentVehicle.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA — DECLARES_METHOD → CurrentVehicle.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA — DECLARES_METHOD → CurrentVehicle.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA — DECLARES_METHOD → CurrentVehicle.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA — DECLARES_METHOD → CurrentVehicle.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- CurrentVehicle.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- CurrentVehicle.SeasonType — DECLARES_METHOD → CurrentVehicle.SeasonType.fromArenaKind (Runtime class dictionary)
- CurrentVehicle.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- CurrentVehicle.VEHPREVIEW_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._Vehicle__createModules (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._buildCrew (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._calcSellPrice (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._compare (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._getDescriptor (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._getShortInfo (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._mayPurchase (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._parseCompDescr (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._parserOptDevs (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle._sortByType (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.calcCrewBonuses (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.checkUndamagedState (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.clearCustomState (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.clearPostProgression (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.copyCrew (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.createAppliedOutfits (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getAnchors (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getBonusCamo (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getCrewWithSkills (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getCustomState (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getDisclaimerTag (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getExtraIconInfo (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getGUIEmblemID (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getMechanics (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getNewC11nItems (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getOutfit (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getOutfitComponent (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getPerfectCrew (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getRentPackage (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getShopIcon (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getSimilarCrew (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getState (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getUnlocksDescr (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.hasBonusCamo (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.hasDisclaimer (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.hasLimitedRestore (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.hasLockMode (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.hasOutfit (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.hasStyle (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.initCrew (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.installPostProgression (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.installPostProgressionItem (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isAutoEquipFull (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isAutoLoadFull (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isCustomStateSet (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isGroupReady (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isPreviewAllowed (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isRecentlyRestored (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isRestoreAvailable (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isRestorePossible (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isRoleSlotExists (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isRotationApplied (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.mayPurchase (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.mayRent (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.mayRestore (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.postProgressionAvailability (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.setCustomOutfit (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.setCustomState (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_METHOD → CurrentVehicle.Vehicle.setOutfits (Runtime class dictionary)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.activeInNationGroup (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.ammoMaxSize (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.ammoMinSize (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.battleAbilities (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.battleBoosters (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.bonuses (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.buyPrices (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.canNotBeSold (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.canSell (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.canTradeIn (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.canTradeOff (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.chassis (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.clanLock (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.compactDescr (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.consumables (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.crew (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.crewIndices (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.currentSeasonRent (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.dailyXPFactor (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.discountPercentage (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.engine (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.fuelTank (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.fullDescription (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.groupIDs (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.gun (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.hasBattleTurrets (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.hasConsumables (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.hasCrew (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.hasModulesToSelect (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.hasNationGroup (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.hasOptionalDevices (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.hasRentPackages (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.hasShells (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.hasTurrets (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.health (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.icon (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.iconContour (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.iconSmall (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.iconUnique (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.iconUniqueLight (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.invID (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isAlive (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isAmmoEmpty (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isAmmoFull (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isAutoEquip (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isAutoLoad (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isAutoRentStyle (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isAutoRepair (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isAutoReturn (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isAwaitingBattle (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isBroken (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isCollectible (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isCrewFull (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isCrewHidden (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isCrewLocked (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isDisabled (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isDisabledForBuy (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isEarnCrystals (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isElite (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isEquipmentLocked (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isEvent (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isExternalRent (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isFavorite (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isFreeExchange (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isFreeXpReserve (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isFullyElite (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isInBattle (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isInPrebattle (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isInUnit (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isLocked (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isModeHidden (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isObserver (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isOutfitLocked (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isPostProgressionActive (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isPostProgressionExists (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isPremium (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isPremiumIGR (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isPurchased (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isReadyToFight (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isRentAvailable (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isRentPromotion (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isRentable (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isRented (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isRoleSlotActive (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isScout (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isSeasonRent (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isSecret (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isSelected (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isSpecial (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isStorageHidden (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isTelecom (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isTelecomDealOver (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isTelecomRent (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isTradeInAvailable (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isUnique (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isUnrecoverable (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isWheeledTech (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isWotPlus (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.isXPToTman (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.lastCrew (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.level (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.lock (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.longUserName (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.maxRentDuration (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.minRentDuration (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.minRentPrice (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.miscAttrs (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.modelState (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.modules (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.name (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.optDevices (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.outfits (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.postProgression (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.radio (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.rentCompensation (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.rentExpiryState (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.rentExpiryTime (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.rentLeftBattles (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.rentLeftTime (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.rentLeftWins (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.rentPackages (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.rentalIsActive (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.rentalIsOver (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.repairCost (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.restorePrice (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.role (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.roleActions (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.roleActionsLabels (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.roleLabel (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.rotationGroupIdx (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.rotationGroupNum (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.searchableShortUserName (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.searchableUserName (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.settings (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.setupLayouts (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.shells (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.shortUserName (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.tags (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.tradeOffPrice (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.turret (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.type (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.typeBigIconResource (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.typeDescr (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.typeOfLockingArena (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.typeUserName (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.unlockedBy (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.userName (Runtime property descriptor)
- CurrentVehicle.Vehicle — DECLARES_PROPERTY → CurrentVehicle.Vehicle.xp (Runtime property descriptor)
- CurrentVehicle.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting._Waiting__getWaiting (Runtime class dictionary)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting.cancelCallback (Runtime class dictionary)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting.close (Runtime class dictionary)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting.getSuspendedWaiting (Runtime class dictionary)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting.getWaiting (Runtime class dictionary)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting.getWaitingView (Runtime class dictionary)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting.hide (Runtime class dictionary)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting.isOpened (Runtime class dictionary)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting.isResumeLocked (Runtime class dictionary)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting.isSuspended (Runtime class dictionary)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting.isVisible (Runtime class dictionary)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting.resume (Runtime class dictionary)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting.rollback (Runtime class dictionary)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting.show (Runtime class dictionary)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting.snapshort (Runtime class dictionary)
- CurrentVehicle.Waiting — DECLARES_METHOD → CurrentVehicle.Waiting.suspend (Runtime class dictionary)
- CurrentVehicle.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle._addListeners (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle._changeDone (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle._clearChangeCallback (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle._onInventoryUpdate (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle._onPostProgressionUpdate (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle._onSyncCompleted (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle._removeListeners (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle._selectVehicle (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle._setChangeCallback (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle.destroy (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle.init (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle.isCollectible (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle.isPresent (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle.refreshModel (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle.selectNoVehicle (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle.selectVehicle (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_METHOD → CurrentVehicle._CachedVehicle.updateVehicleDescriptorInModel (Runtime class dictionary)
- CurrentVehicle._CachedVehicle — DECLARES_PROPERTY → CurrentVehicle._CachedVehicle.intCD (Runtime property descriptor)
- CurrentVehicle._CachedVehicle — DECLARES_PROPERTY → CurrentVehicle._CachedVehicle.invID (Runtime property descriptor)
- CurrentVehicle._CachedVehicle — DECLARES_PROPERTY → CurrentVehicle._CachedVehicle.item (Runtime property descriptor)
- CurrentVehicle._CachedVehicle — INHERITS → __builtin__.object (Runtime class __bases__)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle._CurrentPreviewVehicle__getPreviewOutfitByStyle (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle._CurrentPreviewVehicle__getPreviewVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle._CurrentPreviewVehicle__isNeedToRefreshVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle._CurrentPreviewVehicle__makePreviewVehicleFromStrCD (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle._addListeners (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle._applyCamouflageTTC (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle._onInventoryUpdate (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle._onPostProgressionUpdate (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle._onUpdateUnlocks (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle._selectVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle.destroy (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle.getVehiclePreviewType (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle.hasModulesToSelect (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle.init (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle.installComponent (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle.isModified (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle.isPostProgressionExists (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle.previewCamouflage (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle.previewStyle (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle.refreshModel (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle.resetAppearance (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle.selectHeroTank (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle.selectNoVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle.selectVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_METHOD → CurrentVehicle._CurrentPreviewVehicle.updateVehicleDescriptorInModel (Runtime class dictionary)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_PROPERTY → CurrentVehicle._CurrentPreviewVehicle.defaultItem (Runtime property descriptor)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_PROPERTY → CurrentVehicle._CurrentPreviewVehicle.intCD (Runtime property descriptor)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_PROPERTY → CurrentVehicle._CurrentPreviewVehicle.invID (Runtime property descriptor)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_PROPERTY → CurrentVehicle._CurrentPreviewVehicle.isHeroTank (Runtime property descriptor)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_PROPERTY → CurrentVehicle._CurrentPreviewVehicle.item (Runtime property descriptor)
- CurrentVehicle._CurrentPreviewVehicle — DECLARES_PROPERTY → CurrentVehicle._CurrentPreviewVehicle.vehicleEntityID (Runtime property descriptor)
- CurrentVehicle._CurrentPreviewVehicle — INHERITS → CurrentVehicle._CachedVehicle (Runtime class __bases__)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle._CurrentVehicle__checkPrebattleLockedVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle._CurrentVehicle__isVehicleSuitable (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle._CurrentVehicle__updateBattleRoyaleData (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle._addListeners (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle._onInventoryUpdate (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle._onPostProgressionUpdate (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle._removeListeners (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle._selectVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.destroy (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.getDossier (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.getHangarMessage (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.getViewState (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.hasCrew (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.init (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isAlive (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isAutoEquipFull (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isAutoLoadFull (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isAwaitingBattle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isBroken (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isClanLock (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isCrewFull (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isCustomizationEnabled (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isDisabled (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isDisabledInPremIGR (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isDisabledInRent (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isDisabledInRoaming (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isEasyTankEquipEnabled (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isEquipmentLocked (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isEvent (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isGroupReady (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isInBattle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isInHangar (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isInPrebattle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isLocked (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isObserver (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isOnlyForBattleRoyaleBattles (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isOnlyForComp7Battles (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isOnlyForEpicBattles (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isOnlyForEventBattles (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isOptionalDevicesLocked (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isOutfitLocked (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isPremiumIGR (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isReadyToFight (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isReadyToPrebattle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isRotationGroupLocked (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isTelecom (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isUnsuitableToQueue (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.isWotPlus (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.onIgrTypeChanged (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.onLocksUpdate (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.onRentChange (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.onRotationUpdate (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.refreshModel (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.selectGuiVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.selectNoVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.selectVehicle (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.selectVehicleByCD (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_METHOD → CurrentVehicle._CurrentVehicle.updateVehicleDescriptorInModel (Runtime class dictionary)
- CurrentVehicle._CurrentVehicle — DECLARES_PROPERTY → CurrentVehicle._CurrentVehicle.intCD (Runtime property descriptor)
- CurrentVehicle._CurrentVehicle — DECLARES_PROPERTY → CurrentVehicle._CurrentVehicle.invID (Runtime property descriptor)
- CurrentVehicle._CurrentVehicle — DECLARES_PROPERTY → CurrentVehicle._CurrentVehicle.item (Runtime property descriptor)
- CurrentVehicle._CurrentVehicle — DECLARES_PROPERTY → CurrentVehicle._CurrentVehicle.strCD (Runtime property descriptor)
- CurrentVehicle._CurrentVehicle — INHERITS → CurrentVehicle._CachedVehicle (Runtime class __bases__)
- CurrentVehicle._RegularPreviewAppearance — DECLARES_METHOD → CurrentVehicle._RegularPreviewAppearance.refreshVehicle (Runtime class dictionary)
- CurrentVehicle._RegularPreviewAppearance — DECLARES_PROPERTY → CurrentVehicle._RegularPreviewAppearance.vehicleEntityID (Runtime property descriptor)
- CurrentVehicle._RegularPreviewAppearance — INHERITS → CurrentVehicle.PreviewAppearance (Runtime class __bases__)
- CurrentVehicle — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- CurrentVehicle — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- CurrentVehicle — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- CurrentVehicle — EXPOSES_RUNTIME_INSTANCE → gui.active_vehicle.ActiveVehicleSeasonType (Instance found in module global namespace)
- CurrentVehicle — IMPORTS → BigWorld (Runtime module namespace reference)
- CurrentVehicle — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- CurrentVehicle — IMPORTS → helpers.dependency (Runtime module namespace reference)
- CurrentVehicle — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:07Z | runtime_introspection | Read-only REPL inventory: 743 symbols and 733 relationships.
- 2026-12-13T12:16:54Z | runtime_introspection | Read-only REPL inventory: 743 symbols and 733 relationships.
