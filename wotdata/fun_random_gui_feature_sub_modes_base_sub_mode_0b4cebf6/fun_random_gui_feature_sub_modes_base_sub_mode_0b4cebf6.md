# fun_random.gui.feature.sub_modes.base_sub_mode runtime API

- Module: fun_random.gui.feature.sub_modes.base_sub_mode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:54Z
- Symbols: 476
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.sub_modes.base_sub_mode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "BATTLE_MODE_VEH_TAGS_EXCEPT_FUN", 
    "CycleStatus", 
    "Event", 
    "EventManager", 
    "FunBaseSubMode", 
    "FunEventType", 
    "FunPeriodInfo", 
    "FunRandomSeason", 
    "FunSubModeConfig", 
    "FunSubModeConfigurationProvider", 
    "FunTimersShifts", 
    "IFunSubMode", 
    "IItemsCache", 
    "ISeasonProvider", 
    "ModifiersDataProvider", 
    "Notifiable", 
    "PRE_QUEUE_RESTRICTION", 
    "PerformanceAlertInfo", 
    "R", 
    "REQ_CRITERIA", 
    "SeasonProvider", 
    "SimpleNotifier", 
    "TimerNotifier", 
    "UNIT_RESTRICTION", 
    "ValidationResult", 
    "Vehicle", 
    "absolute_import", 
    "dependency", 
    "setSubModeDefaultSettings", 
    "time_utils", 
    "typing"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.CycleStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CURRENT", 
    "FUTURE", 
    "PAST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Event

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

### fun_random.gui.feature.sub_modes.base_sub_mode.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Event"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.EventManager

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

### fun_random.gui.feature.sub_modes.base_sub_mode.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.EventManager"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.EventManager"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.EventManager"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_CONFIGURATION_PATH", 
    "_FunBaseSubMode__createConfigurationProvider", 
    "_FunBaseSubMode__getAllowedVehiclesCriteria", 
    "_FunBaseSubMode__getSuitableVehiclesCriteria", 
    "_FunBaseSubMode__itemsCache", 
    "_PERIOD_INFO_CLASS", 
    "_addSubModeDefaultAccountSettings", 
    "_createSeason", 
    "_em", 
    "_modifiersDataProvider", 
    "_performanceAlertInfo", 
    "_settings", 
    "_subModeStatusTick", 
    "_subModeStatusUpdate", 
    "_updateSettings", 
    "destroy", 
    "getAssetsPointer", 
    "getCarouselBaseCriteria", 
    "getConfigurationModel", 
    "getEventEndTimestamp", 
    "getIconsResRoot", 
    "getLocalsResRoot", 
    "getModeSettings", 
    "getModifiersDataProvider", 
    "getPerformanceAlertGroup", 
    "getPriority", 
    "getSettings", 
    "getSubModeID", 
    "getSubModeImpl", 
    "getSuitableVehicles", 
    "getTimer", 
    "hasSuitableVehicles", 
    "init", 
    "isAvailable", 
    "isBattlesPossible", 
    "isEnabled", 
    "isEntryPointAvailable", 
    "isLastActiveCycleEnded", 
    "isSquadAvailable", 
    "isSuitableVehicle", 
    "isSuitableVehicleAvailable", 
    "resolveVehicleViewState", 
    "updateSettings"
  ], 
  "bases": [
    "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode", 
    "gui.game_control.season_provider.SeasonProvider"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._FunBaseSubMode__createConfigurationProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._FunBaseSubMode__getAllowedVehiclesCriteria

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._FunBaseSubMode__getSuitableVehiclesCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._addSubModeDefaultAccountSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._subModeStatusTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._subModeStatusUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._updateSettings

- Kind: method
- Signature: (self, subModeSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getAssetsPointer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getCarouselBaseCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getIconsResRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getLocalsResRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getModifiersDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getPerformanceAlertGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getSubModeImpl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isBattlesPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isEntryPointAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isLastActiveCycleEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isSquadAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isSuitableVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isSuitableVehicleAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.resolveVehicleViewState

- Kind: method
- Signature: (self, viewState, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.updateSettings

- Kind: method
- Signature: (self, subModeSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "PROGRESSION_TICK", 
    "PROGRESSION_UPDATE", 
    "SUB_SELECTION", 
    "SUB_SETTINGS", 
    "SUB_STATUS_TICK", 
    "SUB_STATUS_UPDATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunPeriodInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getVO"
  ], 
  "bases": [
    "gui.periodic_battles.models.PeriodInfo", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunPeriodInfo.getVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunPeriodInfo"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunRandomSeason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getUserName"
  ], 
  "bases": [
    "season_common.GameSeason"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunRandomSeason.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunRandomSeason"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FunSubModeConfig__filterAllowedFields", 
    "_FunSubModeConfig__packConfigPart", 
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunSubModeConfig"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig._FunSubModeConfig__filterAllowedFields

- Kind: method
- Signature: (cls, data, allowedFields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig._FunSubModeConfig__packConfigPart

- Kind: method
- Signature: (cls, configPartCls, configPartName, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CONFIGURATION_SCHEMA", 
    "_EMPTY_CONFIGURATION_PATH", 
    "_getRuntimeConfiguration", 
    "getConfigurationModel"
  ], 
  "bases": [
    "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider._getRuntimeConfiguration

- Kind: method
- Signature: (self, subMode, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.FunTimersShifts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NOTIFICATIONS", 
    "PROGRESSION", 
    "SUB_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "destroy", 
    "getAssetsPointer", 
    "getCarouselBaseCriteria", 
    "getConfigurationModel", 
    "getIconsResRoot", 
    "getLocalsResRoot", 
    "getModifiersDataProvider", 
    "getPerformanceAlertGroup", 
    "getPriority", 
    "getSettings", 
    "getSubModeID", 
    "getSubModeImpl", 
    "getSuitableVehicles", 
    "hasSuitableVehicles", 
    "init", 
    "isEnabled", 
    "isEntryPointAvailable", 
    "isLastActiveCycleEnded", 
    "isSquadAvailable", 
    "isSuitableVehicle", 
    "isSuitableVehicleAvailable", 
    "onSubModeEvent", 
    "resolveVehicleViewState", 
    "updateSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeasonProvider", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getAssetsPointer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getCarouselBaseCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getIconsResRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getLocalsResRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getModifiersDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getPerformanceAlertGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getSubModeImpl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isEntryPointAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isLastActiveCycleEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isSquadAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isSuitableVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isSuitableVehicleAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.resolveVehicleViewState

- Kind: method
- Signature: (self, viewState, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.updateSettings

- Kind: method
- Signature: (self, subModeSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache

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

### fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getModeSettings", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "isAvailable", 
    "isBattlesPossible", 
    "isFrozen", 
    "isInPrimeTime", 
    "isNotSet", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ModifiersDataProvider__domains", 
    "_ModifiersDataProvider__modifiers", 
    "_ModifiersDataProvider__modifiersByDomain", 
    "_readClientDomain", 
    "getDomainModifiers", 
    "getDomains", 
    "getModifiers", 
    "isHiddenModifier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider._readClientDomain

- Kind: method
- Signature: (self, modifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider.getDomainModifiers

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider.getDomains

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider.getModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider.isHiddenModifier

- Kind: method
- Signature: (cls, mod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.PRE_QUEUE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DEFAULT_ALERT_GROUP", 
    "_analyzeClientSystem", 
    "performanceGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo._analyzeClientSystem

- Kind: method
- Signature: (self, alertType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo.performanceGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA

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

### fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_ALERT_DATA_CLASS", 
    "_PERIOD_INFO_CLASS", 
    "_SeasonProvider__connectionMgr", 
    "_SeasonProvider__getNow", 
    "_SeasonProvider__getSeasonSettings", 
    "_createSeason", 
    "_getAlertBlockData", 
    "_getAllPeripheryIDs", 
    "_getHostList", 
    "_hasPrimeStatusServer", 
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getMinNonZeroPrimeDelta", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "isAvailable", 
    "isBattlesPossible", 
    "isFrozen", 
    "isInPrimeTime", 
    "isNotSet", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._SeasonProvider__getNow

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._SeasonProvider__getSeasonSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._getAlertBlockData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._getAllPeripheryIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._getHostList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._hasPrimeStatusServer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getMinNonZeroPrimeDelta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SimpleNotifier"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.TimerNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.TimerNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.TimerNotifier"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.UNIT_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle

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

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.setSubModeDefaultSettings

- Kind: function
- Signature: (subModeKey)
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

- fun_random.gui.feature.sub_modes.base_sub_mode.CycleStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.EventManager — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.EventManager.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.EventManager — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.EventManager.register (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.EventManager — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.EventManager.hasAnyListener (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.Event — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Event.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._FunBaseSubMode__createConfigurationProvider (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._FunBaseSubMode__getAllowedVehiclesCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._FunBaseSubMode__getSuitableVehiclesCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._addSubModeDefaultAccountSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._createSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._subModeStatusTick (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._subModeStatusUpdate (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.destroy (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getCarouselBaseCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getEventEndTimestamp (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getIconsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getLocalsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getModeSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getPerformanceAlertGroup (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getPriority (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getSubModeImpl (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.hasSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.init (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isBattlesPossible (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isEntryPointAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isLastActiveCycleEnded (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isSquadAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isSuitableVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isSuitableVehicleAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.resolveVehicleViewState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — INHERITS → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode — INHERITS → gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunEventType — INHERITS → enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunPeriodInfo — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunPeriodInfo.getVO (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunPeriodInfo — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunPeriodInfo — INHERITS → gui.periodic_battles.models.PeriodInfo (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunRandomSeason — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunRandomSeason.getUserName (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunRandomSeason — INHERITS → season_common.GameSeason (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider — INHERITS → fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig._FunSubModeConfig__filterAllowedFields (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig._FunSubModeConfig__packConfigPart (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig.defaults (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig — INHERITS → fun_random.helpers.server_settings._FunSubModeConfig (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunTimersShifts — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.destroy (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getCarouselBaseCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getIconsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getLocalsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getPerformanceAlertGroup (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getPriority (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getSubModeImpl (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.hasSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.init (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isEntryPointAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isLastActiveCycleEnded (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isSquadAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isSuitableVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isSuitableVehicleAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.resolveVehicleViewState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.init (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.onDisconnected (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.update (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.items (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getAllSeasons (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentCycleID (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getModeSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getNextSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPeriodInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPreviousSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPrimeTimes (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getSeasonsPassed (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasAnySeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isBattlesPossible (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isFrozen (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isInPrimeTime (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isNotSet (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider._readClientDomain (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider.getDomainModifiers (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider.getDomains (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider.getModifiers (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider.isHiddenModifier (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable.addNotificator (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable.addNotificators (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable.clearNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable.startNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable.stopNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.PRE_QUEUE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo._analyzeClientSystem (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo.performanceGroup (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._createSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._getHostList (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getAllSeasons (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getNextSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasAnySeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isFrozen (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isNotSet (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.SimpleNotifier — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.TimerNotifier — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.TimerNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.UNIT_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult._asdict (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult._make (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult._replace (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult.ctx (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult.isValid (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult.restriction (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__createModules (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._buildCrew (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._calcSellPrice (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._compare (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._getDescriptor (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._getShortInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._mayPurchase (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._parseCompDescr (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._parserOptDevs (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._sortByType (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.calcCrewBonuses (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.checkUndamagedState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.clearCustomState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.clearPostProgression (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.copyCrew (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.createAppliedOutfits (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAnchors (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getBonusCamo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrewWithSkills (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCustomState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getDisclaimerTag (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getExtraIconInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getGUIEmblemID (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getMechanics (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getNewC11nItems (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getOutfit (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getOutfitComponent (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getPerfectCrew (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getRentPackage (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getShopIcon (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getSimilarCrew (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getUnlocksDescr (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasBonusCamo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasDisclaimer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasLimitedRestore (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasLockMode (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasOutfit (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasStyle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.initCrew (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.installPostProgression (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.installPostProgressionItem (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoEquipFull (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoLoadFull (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCustomStateSet (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isGroupReady (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPreviewAllowed (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRecentlyRestored (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRestoreAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRestorePossible (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRoleSlotExists (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRotationApplied (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayPurchase (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayRent (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayRestore (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.postProgressionAvailability (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setCustomOutfit (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setCustomState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_METHOD → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setOutfits (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.activeInNationGroup (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.ammoMaxSize (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.ammoMinSize (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.battleAbilities (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.battleBoosters (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.bonuses (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.buyPrices (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canNotBeSold (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canSell (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canTradeIn (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canTradeOff (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.chassis (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.clanLock (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.compactDescr (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.consumables (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.crew (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.crewIndices (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.currentSeasonRent (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.dailyXPFactor (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.discountPercentage (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.engine (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.fuelTank (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.fullDescription (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.groupIDs (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.gun (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasBattleTurrets (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasConsumables (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasCrew (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasModulesToSelect (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasNationGroup (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasOptionalDevices (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasRentPackages (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasShells (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasTurrets (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.health (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.icon (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconContour (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconSmall (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconUnique (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconUniqueLight (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.invID (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAlive (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoEmpty (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoFull (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoEquip (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoLoad (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoRentStyle (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoRepair (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoReturn (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAwaitingBattle (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isBroken (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCollectible (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewFull (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewHidden (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewLocked (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isDisabled (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isDisabledForBuy (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEarnCrystals (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isElite (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEquipmentLocked (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEvent (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isExternalRent (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFavorite (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFreeExchange (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFreeXpReserve (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFullyElite (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInBattle (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInPrebattle (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInUnit (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isLocked (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isModeHidden (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isObserver (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOutfitLocked (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPostProgressionActive (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPostProgressionExists (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPremium (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPremiumIGR (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPurchased (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isReadyToFight (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRentAvailable (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRentPromotion (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRentable (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRented (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRoleSlotActive (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isScout (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSeasonRent (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSecret (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSelected (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSpecial (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isStorageHidden (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTelecom (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTelecomDealOver (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTelecomRent (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTradeInAvailable (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isUnique (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isUnrecoverable (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isWheeledTech (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isWotPlus (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isXPToTman (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.lastCrew (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.level (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.lock (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.longUserName (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.maxRentDuration (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.minRentDuration (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.minRentPrice (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.miscAttrs (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.modelState (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.modules (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.name (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.optDevices (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.outfits (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.postProgression (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.radio (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentCompensation (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentExpiryState (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentExpiryTime (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentLeftBattles (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentLeftTime (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentLeftWins (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentPackages (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentalIsActive (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentalIsOver (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.repairCost (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.restorePrice (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.role (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.roleActions (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.roleActionsLabels (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.roleLabel (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rotationGroupIdx (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rotationGroupNum (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.searchableShortUserName (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.searchableUserName (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.settings (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setupLayouts (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.shells (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.shortUserName (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tags (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tradeOffPrice (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.turret (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.type (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeBigIconResource (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeDescr (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeOfLockingArena (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeUserName (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.unlockedBy (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.userName (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — DECLARES_PROPERTY → fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.xp (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.feature.sub_modes.base_sub_mode — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- fun_random.gui.feature.sub_modes.base_sub_mode — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:07Z | runtime_introspection | Read-only REPL inventory: 476 symbols and 480 relationships.
- 2026-12-13T12:17:54Z | runtime_introspection | Read-only REPL inventory: 476 symbols and 480 relationships.
