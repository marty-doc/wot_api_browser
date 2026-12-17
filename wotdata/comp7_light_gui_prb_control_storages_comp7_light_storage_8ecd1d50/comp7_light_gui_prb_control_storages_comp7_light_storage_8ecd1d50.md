# comp7_light.gui.prb_control.storages.comp7_light_storage runtime API

- Module: comp7_light.gui.prb_control.storages.comp7_light_storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:26Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### comp7_light.gui.prb_control.storages.comp7_light_storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "Comp7LightStorage", 
    "IComp7LightController", 
    "SessionStorage", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.ARENA_GUI_TYPE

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
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7LightStorage__comp7LightController", 
    "_GUI_TYPE", 
    "_determineSelection", 
    "isModeSelected"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage._determineSelection

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/storages/comp7_light_storage.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/prb_control/storages/comp7_light_storage.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController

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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController", 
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

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_GUI_TYPE", 
    "_determineSelection", 
    "_isSelected", 
    "clear", 
    "isModeSelected", 
    "onAvatarBecomePlayer", 
    "release", 
    "suspend"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage._determineSelection

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/local_storage.py", 
    "first_line": 63, 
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

- comp7_light.gui.prb_control.storages.comp7_light_storage.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7_light.gui.prb_control.storages.comp7_light_storage.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage._determineSelection (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage.isModeSelected (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage — INHERITS → gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage._determineSelection (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.clear (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.isModeSelected (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.onAvatarBecomePlayer (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.release (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage — DECLARES_METHOD → comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.suspend (Runtime class dictionary)
- comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage — INHERITS → gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- comp7_light.gui.prb_control.storages.comp7_light_storage — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:26Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 35 relationships.
