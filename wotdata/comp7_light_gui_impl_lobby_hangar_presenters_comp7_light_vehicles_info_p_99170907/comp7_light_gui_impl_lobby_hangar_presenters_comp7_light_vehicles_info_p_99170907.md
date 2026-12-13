# comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter runtime API

- Module: comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:44Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Comp7CoreVehiclesInfoPresenter", 
    "Comp7LightVehiclesInfoPresenter", 
    "IComp7LightController", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter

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
    "_modeController", 
    "_toModelItem"
  ], 
  "bases": [
    "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
  ]
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._toModelItem

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7LightVehiclesInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7LightVehiclesInfoPresenter__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_modeController"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter"
  ]
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7LightVehiclesInfoPresenter._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7LightVehiclesInfoPresenter"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController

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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter — INHERITS → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7LightVehiclesInfoPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7LightVehiclesInfoPresenter._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7LightVehiclesInfoPresenter — INHERITS → comp7_core.gui.impl.lobby.hangar.presenters.comp7_core_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:44Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 28 relationships.
