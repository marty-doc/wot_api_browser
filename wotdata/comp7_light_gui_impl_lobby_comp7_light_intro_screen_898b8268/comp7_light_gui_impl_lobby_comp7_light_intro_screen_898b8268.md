# comp7_light.gui.impl.lobby.comp7_light_intro_screen runtime API

- Module: comp7_light.gui.impl.lobby.comp7_light_intro_screen
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:09Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.comp7_light_intro_screen

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "COMP7_LIGHT_TOOLTIPS", 
    "Comp7LightIntroScreen", 
    "IComp7LightController", 
    "IntroScreen", 
    "IntroScreenModel", 
    "SeasonName", 
    "SeasonState", 
    "YearState", 
    "absolute_import", 
    "dependency", 
    "updateComp7LightLastSeason"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.COMP7_LIGHT_TOOLTIPS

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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_Comp7LightIntroScreen__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_modeController", 
    "_modelClazz", 
    "_onLoaded", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_yearStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._calendarDayTooltipID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._modelClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._onLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/comp7_light_intro_screen.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._yearStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController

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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_IntroScreen__addListeners", 
    "_IntroScreen__onClose", 
    "_IntroScreen__onPollServerTime", 
    "_IntroScreen__onStatusUpdated", 
    "_IntroScreen__removeListeners", 
    "_IntroScreen__settingsCore", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_finalize", 
    "_modeController", 
    "_modelClazz", 
    "_onLoading", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_updateData", 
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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__onPollServerTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__onStatusUpdated

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._calendarDayTooltipID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._modelClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._onLoading

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._yearStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getScheduleInfoType", 
    "getVehicleLevels", 
    "getVehicleLevelsType", 
    "onClose", 
    "scheduleInfo", 
    "setVehicleLevels"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/intro_screen_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.getScheduleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/intro_screen_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.getVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/intro_screen_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.getVehicleLevelsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/intro_screen_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.scheduleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel"
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.setVehicleLevels

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/intro_screen_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonName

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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonState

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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.YearState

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

### comp7_light.gui.impl.lobby.comp7_light_intro_screen.updateComp7LightLastSeason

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.comp7_light_intro_screen.COMP7_LIGHT_TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._onLoaded (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._modelClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._seasonNameClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._seasonStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen._yearStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.Comp7LightIntroScreen — INHERITS → comp7_core.gui.impl.lobby.intro_screen.IntroScreen (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.getScheduleInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.getVehicleLevels (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.getVehicleLevelsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.setVehicleLevels (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel.scheduleInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreenModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__addListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__onClose (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__onPollServerTime (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__onStatusUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._IntroScreen__removeListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._updateData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen.onPrbEntitySwitched (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._modelClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._seasonNameClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._seasonStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen._yearStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.IntroScreen — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.SeasonState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen.YearState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_intro_screen — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:09Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 61 relationships.
