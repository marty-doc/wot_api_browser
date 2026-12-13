# comp7_light.gui.game_control.comp7_light_controller runtime API

- Module: comp7_light.gui.game_control.comp7_light_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:25Z
- Symbols: 173
- Resources: 0

## Runtime symbols

### comp7_light.gui.game_control.comp7_light_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "COMP7_LIGHT_SCENE", 
    "Comp7LightController", 
    "Comp7LightServerSettings", 
    "Configs", 
    "Event", 
    "EventManager", 
    "FUNCTIONAL_FLAG", 
    "IComp7LightController", 
    "IComp7LightProgressionController", 
    "IGlobalListener", 
    "IHangarSpaceSwitchController", 
    "IItemsCache", 
    "Notifiable", 
    "PRE_QUEUE_RESTRICTION", 
    "REQ_CRITERIA", 
    "ROLE_TYPE_TO_LABEL", 
    "SeasonProvider", 
    "SimpleNotifier", 
    "TimerNotifier", 
    "ValidationResult", 
    "absolute_import", 
    "dependency", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### comp7_light.gui.game_control.comp7_light_controller.COMP7_LIGHT_SCENE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_Comp7LightController__applyRoleEquipmentOverrides", 
    "_Comp7LightController__clearServerSettings", 
    "_Comp7LightController__comp7LightCriteria", 
    "_Comp7LightController__filterEnabledVehiclesCriteria", 
    "_Comp7LightController__initServerSettings", 
    "_Comp7LightController__itemsCache", 
    "_Comp7LightController__onCheckSceneChange", 
    "_Comp7LightController__onServerSettingsChanged", 
    "_Comp7LightController__progressionController", 
    "_Comp7LightController__resetTimer", 
    "_Comp7LightController__roleEquipments", 
    "_Comp7LightController__spaceSwitchController", 
    "_Comp7LightController__timerTick", 
    "_Comp7LightController__timerUpdate", 
    "_Comp7LightController__updateProgressionSettings", 
    "battleModifiers", 
    "fini", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getModeSettings", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasActiveSeason", 
    "hasSuitableVehicles", 
    "init", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.game_control.season_provider.SeasonProvider", 
    "skeletons.gui.game_control.IComp7LightController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__applyRoleEquipmentOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__clearServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__comp7LightCriteria

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__filterEnabledVehiclesCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__initServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__onCheckSceneChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__resetTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__roleEquipments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__timerTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__updateProgressionSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_Comp7LightServerSettings__lobbyContext", 
    "_Comp7LightServerSettings__onServerSettingsChanged", 
    "_Comp7LightServerSettings__setInitialValues", 
    "_Comp7LightServerSettings__update", 
    "comp7LightConfig", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings._Comp7LightServerSettings__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings._Comp7LightServerSettings__setInitialValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings._Comp7LightServerSettings__update

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings.comp7LightConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings"
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings"
}

### comp7_light.gui.game_control.comp7_light_controller.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "COMP7_LIGHT_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.gui.game_control.comp7_light_controller.EventManager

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

### comp7_light.gui.game_control.comp7_light_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.EventManager"
}

### comp7_light.gui.game_control.comp7_light_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.EventManager"
}

### comp7_light.gui.game_control.comp7_light_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.EventManager"
}

### comp7_light.gui.game_control.comp7_light_controller.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "fini", 
    "getCurPoints", 
    "getCurrentStageData", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "getProgressionLevelsData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getCurrentStageData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getProgressionLevelsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.isFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.progressionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.saveCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController"
}

### comp7_light.gui.game_control.comp7_light_controller.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### comp7_light.gui.game_control.comp7_light_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IGlobalListener"
}

### comp7_light.gui.game_control.comp7_light_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IGlobalListener"
}

### comp7_light.gui.game_control.comp7_light_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IGlobalListener"
}

### comp7_light.gui.game_control.comp7_light_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IGlobalListener"
}

### comp7_light.gui.game_control.comp7_light_controller.IHangarSpaceSwitchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7_light.gui.game_control.comp7_light_controller.IHangarSpaceSwitchController.hangarSpaceUpdate

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IHangarSpaceSwitchController"
}

### comp7_light.gui.game_control.comp7_light_controller.IHangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IHangarSpaceSwitchController"
}

### comp7_light.gui.game_control.comp7_light_controller.IItemsCache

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

### comp7_light.gui.game_control.comp7_light_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IItemsCache"
}

### comp7_light.gui.game_control.comp7_light_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IItemsCache"
}

### comp7_light.gui.game_control.comp7_light_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IItemsCache"
}

### comp7_light.gui.game_control.comp7_light_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IItemsCache"
}

### comp7_light.gui.game_control.comp7_light_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IItemsCache"
}

### comp7_light.gui.game_control.comp7_light_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IItemsCache"
}

### comp7_light.gui.game_control.comp7_light_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IItemsCache"
}

### comp7_light.gui.game_control.comp7_light_controller.Notifiable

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

### comp7_light.gui.game_control.comp7_light_controller.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Notifiable"
}

### comp7_light.gui.game_control.comp7_light_controller.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Notifiable"
}

### comp7_light.gui.game_control.comp7_light_controller.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Notifiable"
}

### comp7_light.gui.game_control.comp7_light_controller.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Notifiable"
}

### comp7_light.gui.game_control.comp7_light_controller.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Notifiable"
}

### comp7_light.gui.game_control.comp7_light_controller.PRE_QUEUE_RESTRICTION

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

### comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA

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

### comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA"
}

### comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA"
}

### comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA"
}

### comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA"
}

### comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA"
}

### comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA"
}

### comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider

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

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._SeasonProvider__getNow

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._SeasonProvider__getSeasonSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._getAlertBlockData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._getAllPeripheryIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._getHostList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._hasPrimeStatusServer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getMinNonZeroPrimeDelta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider"
}

### comp7_light.gui.game_control.comp7_light_controller.SimpleNotifier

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

### comp7_light.gui.game_control.comp7_light_controller.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SimpleNotifier"
}

### comp7_light.gui.game_control.comp7_light_controller.TimerNotifier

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

### comp7_light.gui.game_control.comp7_light_controller.TimerNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.TimerNotifier"
}

### comp7_light.gui.game_control.comp7_light_controller.ValidationResult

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

### comp7_light.gui.game_control.comp7_light_controller.ValidationResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.ValidationResult"
}

### comp7_light.gui.game_control.comp7_light_controller.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.ValidationResult"
}

### comp7_light.gui.game_control.comp7_light_controller.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.ValidationResult"
}

### comp7_light.gui.game_control.comp7_light_controller.ValidationResult.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.ValidationResult"
}

### comp7_light.gui.game_control.comp7_light_controller.ValidationResult.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.ValidationResult"
}

### comp7_light.gui.game_control.comp7_light_controller.ValidationResult.restriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.ValidationResult"
}

### comp7_light.gui.game_control.comp7_light_controller.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.game_control.comp7_light_controller.viewvalues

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

- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__applyRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__clearServerSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__comp7LightCriteria (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__filterEnabledVehiclesCriteria (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__initServerSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__onCheckSceneChange (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__onServerSettingsChanged (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__resetTimer (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__timerTick (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__timerUpdate (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__updateProgressionSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.fini (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getModeSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.hasActiveSeason (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.init (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.onAccountBecomeNonPlayer (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.onAccountBecomePlayer (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.onAvatarBecomePlayer (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.onConnected (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.onDisconnected (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__roleEquipments (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — INHERITS → gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightController — INHERITS → skeletons.gui.game_control.IComp7LightController (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings._Comp7LightServerSettings__onServerSettingsChanged (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings._Comp7LightServerSettings__setInitialValues (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings._Comp7LightServerSettings__update (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings.fini (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings.comp7LightConfig (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.EventManager — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.EventManager.clear (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.EventManager — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.EventManager.register (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.EventManager — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.EventManager.hasAnyListener (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.fini (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getCurPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getCurrentStageData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getPrevPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getProgessionPointsData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getProgressionData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getProgressionLevelsData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.init (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.saveCurPoints (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.setSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.isEnabled (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.isFinished (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.progressionToken (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.IGlobalListener — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IGlobalListener — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IGlobalListener — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IGlobalListener — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.IHangarSpaceSwitchController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IHangarSpaceSwitchController — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IHangarSpaceSwitchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.IItemsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IItemsCache.fini (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IItemsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IItemsCache.init (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IItemsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IItemsCache — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.IItemsCache.update (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.IItemsCache — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.IItemsCache — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.IItemsCache.items (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.IItemsCache — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.IItemsCache.waitForSync (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.Notifiable — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Notifiable.addNotificator (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Notifiable — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Notifiable.addNotificators (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Notifiable — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Notifiable.clearNotification (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Notifiable — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Notifiable.startNotification (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Notifiable — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.Notifiable.stopNotification (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.PRE_QUEUE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._createSeason (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._getHostList (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getAllSeasons (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getNextSeason (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getSeason (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getTimer (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.hasAnySeason (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isAvailable (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isFrozen (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isNotSet (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SeasonProvider — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.SimpleNotifier — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.TimerNotifier — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.TimerNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller.ValidationResult — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.ValidationResult._asdict (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.ValidationResult — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.ValidationResult._make (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.ValidationResult — DECLARES_METHOD → comp7_light.gui.game_control.comp7_light_controller.ValidationResult._replace (Runtime class dictionary)
- comp7_light.gui.game_control.comp7_light_controller.ValidationResult — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.ValidationResult.ctx (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.ValidationResult — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.ValidationResult.isValid (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.ValidationResult — DECLARES_PROPERTY → comp7_light.gui.game_control.comp7_light_controller.ValidationResult.restriction (Runtime property descriptor)
- comp7_light.gui.game_control.comp7_light_controller.ValidationResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7_light.gui.game_control.comp7_light_controller — IMPORTS → Event (Runtime module namespace reference)
- comp7_light.gui.game_control.comp7_light_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.game_control.comp7_light_controller — IMPORTS → items.vehicles (Runtime module namespace reference)
- comp7_light.gui.game_control.comp7_light_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:30Z | runtime_introspection | Read-only REPL inventory: 173 symbols and 182 relationships.
