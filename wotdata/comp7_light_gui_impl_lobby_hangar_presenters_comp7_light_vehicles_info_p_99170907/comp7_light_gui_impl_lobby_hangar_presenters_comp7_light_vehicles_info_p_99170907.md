# comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter runtime API

- Module: comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:11Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 6, 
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
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7CoreVehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/hangar/presenters/comp7_core_vehicles_info_presenter.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.Comp7LightVehiclesInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 23, 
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
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_vehicles_info_presenter.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4479, 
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

- 2026-12-17T11:59:11Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 28 relationships.
