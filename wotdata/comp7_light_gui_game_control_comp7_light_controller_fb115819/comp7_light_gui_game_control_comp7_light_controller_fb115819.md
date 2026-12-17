# comp7_light.gui.game_control.comp7_light_controller runtime API

- Module: comp7_light.gui.game_control.comp7_light_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:49Z
- Symbols: 173
- Resources: 0

## Runtime symbols

### comp7_light.gui.game_control.comp7_light_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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
  "attribute_count": 44, 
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__clearServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__comp7LightCriteria

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__filterEnabledVehiclesCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__initServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__onCheckSceneChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__resetTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController._Comp7LightController__updateProgressionSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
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
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/comp7_light_controller.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/helpers/comp7_light_server_settings.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings._Comp7LightServerSettings__setInitialValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/helpers/comp7_light_server_settings.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings._Comp7LightServerSettings__update

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/helpers/comp7_light_server_settings.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Comp7LightServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/helpers/comp7_light_server_settings.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 4, 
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController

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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getCurrentStageData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.getProgressionLevelsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController", 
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IComp7LightProgressionController", 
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

### comp7_light.gui.game_control.comp7_light_controller.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.IHangarSpaceSwitchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.IHangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 5, 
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.PRE_QUEUE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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

### comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA", 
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

### comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA", 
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

### comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA", 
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

### comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA", 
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

### comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA", 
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

### comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA", 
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

### comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.REQ_CRITERIA", 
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

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._SeasonProvider__getSeasonSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._createSeason

- Kind: method
- Signature: (self, cycleInfo, seasonData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cycleInfo", 
      "seasonData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._getAlertBlockData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._getAllPeripheryIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._getHostList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider._hasPrimeStatusServer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "states", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getAllSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getClosestStateChangeTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getCurrentCycleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getEventEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getMinNonZeroPrimeDelta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getNextSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getPeriodInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getPreviousSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getPrimeTimeStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID", 
      "primeTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getPrimeTimes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getPrimeTimesForDay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "selectedTime", 
      "groupIdentical"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getQuestsTimerLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getSeason

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getSeasonsPassed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.getTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.hasAnySeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.hasAvailablePrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.hasConfiguredPrimeTimeServers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "now"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isBattlesPossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isInPrimeTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isNotSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SeasonProvider.isWithinSeasonTime

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SeasonProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/season_provider.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.TimerNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.TimerNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ValidationResult(isValid, restriction, ctx)

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.ValidationResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.ValidationResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ValidationResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.ValidationResult", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.comp7_light_controller.ValidationResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ValidationResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.comp7_light_controller.ValidationResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7_light.gui.game_control.comp7_light_controller.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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

- 2026-12-17T11:58:49Z | runtime_introspection | Read-only REPL inventory: 173 symbols and 182 relationships.
