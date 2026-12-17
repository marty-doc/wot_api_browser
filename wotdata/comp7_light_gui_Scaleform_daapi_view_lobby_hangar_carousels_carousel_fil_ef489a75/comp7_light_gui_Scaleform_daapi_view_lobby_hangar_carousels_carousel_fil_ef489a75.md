# comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter runtime API

- Module: comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:29Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLEPASS_CAROUSEL_FILTER_CLIENT_1", 
    "BattlePassCarouselFilter", 
    "BattlePassCriteriesGroup", 
    "COMP7_LIGHT_CAROUSEL_FILTER_1", 
    "COMP7_LIGHT_CAROUSEL_FILTER_2", 
    "COMP7_LIGHT_CAROUSEL_FILTER_3", 
    "COMP7_LIGHT_CAROUSEL_FILTER_CLIENT_1", 
    "Comp7LightCarouselFilter", 
    "Comp7LightCriteriesGroup", 
    "EventCriteriesGroup", 
    "IComp7LightController", 
    "REQ_CRITERIA", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BATTLEPASS_CAROUSEL_FILTER_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BATTLEPASS_CAROUSEL_FILTER_CLIENT_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BattlePassCarouselFilter__battlePassController", 
    "load", 
    "save"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/battle_pass_carousel_filter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/battle_pass_carousel_filter.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BattlePassCriteriesGroup__addGeneralBattlePassCriteria", 
    "_BattlePassCriteriesGroup__battlePassController", 
    "_BattlePassCriteriesGroup__isCommonProgression", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CustomizationCriteriesGroup"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__addGeneralBattlePassCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/battle_pass_carousel_filter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__isCommonProgression

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/battle_pass_carousel_filter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/battle_pass_carousel_filter.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.COMP7_LIGHT_CAROUSEL_FILTER_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.COMP7_LIGHT_CAROUSEL_FILTER_2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.COMP7_LIGHT_CAROUSEL_FILTER_3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.COMP7_LIGHT_CAROUSEL_FILTER_CLIENT_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7LightCarouselFilter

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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7LightCriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Comp7LightCriteriesGroup__comp7LightController", 
    "_comp7LightCriteria", 
    "update"
  ], 
  "bases": [
    "gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7LightCriteriesGroup._comp7LightCriteria

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7LightCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/hangar/carousels/carousel_filter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7LightCriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7LightCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/hangar/carousels/carousel_filter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CriteriesGroup"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup.isApplicableFor

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController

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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController", 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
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

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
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

- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter.load (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter.save (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCarouselFilter — INHERITS → gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__addGeneralBattlePassCriteria (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__isCommonProgression (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup.update (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.BattlePassCriteriesGroup — INHERITS → gui.filters.carousel_filter.CustomizationCriteriesGroup (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7LightCarouselFilter — INHERITS → gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7LightCriteriesGroup — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7LightCriteriesGroup._comp7LightCriteria (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7LightCriteriesGroup — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7LightCriteriesGroup.update (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.Comp7LightCriteriesGroup — INHERITS → gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup.isApplicableFor (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup.update (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.EventCriteriesGroup — INHERITS → gui.filters.carousel_filter.CriteriesGroup (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — DECLARES_METHOD → comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_filter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:29Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 45 relationships.
