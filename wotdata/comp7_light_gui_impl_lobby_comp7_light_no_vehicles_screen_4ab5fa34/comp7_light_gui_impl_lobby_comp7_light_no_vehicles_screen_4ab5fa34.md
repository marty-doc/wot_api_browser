# comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen runtime API

- Module: comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:09Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "COMP7_LIGHT_TOOLTIPS", 
    "Comp7LightNoVehiclesScreen", 
    "ErrorReason", 
    "IComp7LightController", 
    "NoVehiclesScreen", 
    "NoVehiclesScreenModel", 
    "SeasonName", 
    "SeasonState", 
    "YearState", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.COMP7_LIGHT_TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_LIGHT_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_LIGHT_CALENDAR_DAY_INFO", 
    "COMP7_LIGHT_LOBBY_SET", 
    "COMP7_LIGHT_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_LIGHT_SELECTOR_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_Comp7LightNoVehiclesScreen__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_errorReasonClazz", 
    "_modeController", 
    "_modelClazz", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_yearStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen._calendarDayTooltipID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen._errorReasonClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen._modelClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen._yearStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.ErrorReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAN_RECOVER_VEHICLES", 
    "DEFAULT", 
    "NOT_BOUGHT_VEHICLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController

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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_NoVehiclesScreen__addListeners", 
    "_NoVehiclesScreen__onClose", 
    "_NoVehiclesScreen__onModeConfigChanged", 
    "_NoVehiclesScreen__onPollServerTime", 
    "_NoVehiclesScreen__onStatusUpdated", 
    "_NoVehiclesScreen__removeListeners", 
    "_NoVehiclesScreen__updateData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_errorReasonClazz", 
    "_finalize", 
    "_getEvents", 
    "_modeController", 
    "_modelClazz", 
    "_onLoading", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_yearStateClazz", 
    "createToolTip", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onModeConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onPollServerTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onStatusUpdated

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._calendarDayTooltipID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._errorReasonClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._modelClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._yearStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getErrorReason", 
    "getScheduleInfoType", 
    "getVehicleLevels", 
    "getVehicleLevelsType", 
    "onClose", 
    "scheduleInfo", 
    "setErrorReason", 
    "setVehicleLevels"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/no_vehicles_screen_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel.getErrorReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/no_vehicles_screen_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel.getScheduleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/no_vehicles_screen_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel.getVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/no_vehicles_screen_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel.getVehicleLevelsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/no_vehicles_screen_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel.scheduleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel"
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel.setErrorReason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/no_vehicles_screen_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel.setVehicleLevels

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/no_vehicles_screen_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.SeasonName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.SeasonState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.YearState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "FINISHED", 
    "NOTSTARTED", 
    "OFFSEASON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.COMP7_LIGHT_TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen._errorReasonClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen._modelClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen._seasonNameClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen._seasonStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen._yearStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.Comp7LightNoVehiclesScreen — INHERITS → comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.ErrorReason — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel.getErrorReason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel.getScheduleInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel.getVehicleLevels (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel.getVehicleLevelsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel.setErrorReason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel.setVehicleLevels (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel.scheduleInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreenModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__addListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onClose (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onModeConfigChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onPollServerTime (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onStatusUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__removeListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__updateData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen.onPrbEntitySwitched (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._errorReasonClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._modelClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._seasonNameClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._seasonStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen._yearStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.NoVehiclesScreen — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.SeasonState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen.YearState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_no_vehicles_screen — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:09Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 67 relationships.
