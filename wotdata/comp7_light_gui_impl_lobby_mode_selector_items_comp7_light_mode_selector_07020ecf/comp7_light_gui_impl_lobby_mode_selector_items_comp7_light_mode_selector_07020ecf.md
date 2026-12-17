# comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item runtime API

- Module: comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:13Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "Comp7LightModeSelectorItem", 
    "Comp7LightProgressionStatus", 
    "IComp7LightController", 
    "IComp7LightProgressionController", 
    "ModeSelectorComp7LightModel", 
    "ModeSelectorLegacyItem", 
    "ModeSelectorRewardID", 
    "R", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "int2roman", 
    "setBattlePassState", 
    "time_formatters", 
    "time_utils"
  ]
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7LightModeSelectorItem__comp7LightController", 
    "_Comp7LightModeSelectorItem__comp7LightProgressionController", 
    "_Comp7LightModeSelectorItem__fillModeData", 
    "_Comp7LightModeSelectorItem__fillWidgetData", 
    "_Comp7LightModeSelectorItem__getCurrentSeasonTimeLeft", 
    "_Comp7LightModeSelectorItem__onDataChange", 
    "_Comp7LightModeSelectorItem__updateComp7LightData", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onDisposing", 
    "_onInitializing", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem._Comp7LightModeSelectorItem__fillModeData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/mode_selector/items/comp7_light_mode_selector_item.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem._Comp7LightModeSelectorItem__fillWidgetData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/mode_selector/items/comp7_light_mode_selector_item.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem._Comp7LightModeSelectorItem__getCurrentSeasonTimeLeft

- Kind: method
- Signature: (self, currentSeason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSeason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/mode_selector/items/comp7_light_mode_selector_item.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem._Comp7LightModeSelectorItem__onDataChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/mode_selector/items/comp7_light_mode_selector_item.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem._Comp7LightModeSelectorItem__updateComp7LightData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/mode_selector/items/comp7_light_mode_selector_item.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem._onDisposing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/mode_selector/items/comp7_light_mode_selector_item.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/mode_selector/items/comp7_light_mode_selector_item.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem"
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightProgressionStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController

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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController"
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController"
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController"
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.getCurrentStageData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.getProgressionLevelsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.isFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.progressionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.saveCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/skeletons/gui/game_control.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorComp7LightModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getWidgetType", 
    "widget"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel"
  ]
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorComp7LightModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorComp7LightModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_comp7_light_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorComp7LightModel.getWidgetType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorComp7LightModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/mode_selector/mode_selector_comp7_light_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorComp7LightModel.widget

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorComp7LightModel"
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/base_item.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem"
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem"
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem.modeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem"
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorRewardID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ATTACHMENT", 
    "BONES", 
    "BOUNTY_EQUIPMENT", 
    "CREDITS", 
    "CREW", 
    "EXPERIENCE", 
    "EXPERIMENTAL_EQUIPMENT", 
    "IMPROVED_EQUIPMENT", 
    "LOOT_BOXES", 
    "OTHER", 
    "PROGRESSION_STYLE", 
    "RANDOM", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.int2roman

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

### comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.setBattlePassState

- Kind: function
- Signature: (itemVM)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemVM"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/mode_selector/items/__init__.py", 
    "first_line": 26, 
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

- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem._Comp7LightModeSelectorItem__fillModeData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem._Comp7LightModeSelectorItem__fillWidgetData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem._Comp7LightModeSelectorItem__getCurrentSeasonTimeLeft (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem._Comp7LightModeSelectorItem__onDataChange (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem._Comp7LightModeSelectorItem__updateComp7LightData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem._onDisposing (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem._onInitializing (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightModeSelectorItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.Comp7LightProgressionStatus — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.getCurPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.getCurrentStageData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.getPrevPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.getProgessionPointsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.getProgressionData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.getProgressionLevelsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.saveCurPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.setSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.isEnabled (Runtime property descriptor)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.isFinished (Runtime property descriptor)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController.progressionToken (Runtime property descriptor)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.IComp7LightProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorComp7LightModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorComp7LightModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorComp7LightModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorComp7LightModel.getWidgetType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorComp7LightModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorComp7LightModel.widget (Runtime property descriptor)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorComp7LightModel — INHERITS → gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem — DECLARES_METHOD → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorLegacyItem — INHERITS → gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item.ModeSelectorRewardID — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item — IMPORTS → gui.shared.formatters.time_formatters (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.mode_selector.items.comp7_light_mode_selector_item — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:13Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 63 relationships.
