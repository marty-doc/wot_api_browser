# comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips runtime API

- Module: comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:31Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "IComp7LightController", 
    "PrimeTimeStatus", 
    "R", 
    "_getPrimeTimeStatus", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getComp7LightFightBtnTooltipData", 
    "getRandomTooltipData", 
    "int2roman", 
    "makeTooltip"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController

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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips._getPrimeTimeStatus

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.getComp7LightFightBtnTooltipData

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.getRandomTooltipData

- Kind: function
- Signature: (result, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "result", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/header/helpers/fight_btn_tooltips.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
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

- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby.header.helpers.fight_btn_tooltips — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:31Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 25 relationships.
