# comp7_light.arena_components.comp7_light_equipment_component runtime API

- Module: comp7_light.arena_components.comp7_light_equipment_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:45Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### comp7_light.arena_components.comp7_light_equipment_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Comp7CoreEquipmentComponent", 
    "Comp7LightEquipmentComponent", 
    "IComp7LightController", 
    "_AoeHealEffect", 
    "_Comp7LightAoeHealEffect", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_AOE_HEAL_EFFECT", 
    "_Comp7CoreEquipmentComponent__clear", 
    "_Comp7CoreEquipmentComponent__onVehicleFeedbackReceived", 
    "_Comp7CoreEquipmentComponent__sessionProvider", 
    "_Comp7CoreEquipmentComponent__updateAoeEffect", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__updateAoeEffect

- Kind: method
- Signature: (self, eventID, vehicleID, value, effectClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "value", 
      "effectClass"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.arena_components.comp7_light_equipment_component.Comp7LightEquipmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_AOE_HEAL_EFFECT"
  ], 
  "bases": [
    "comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent"
  ]
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController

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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController", 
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

### comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getPath", 
    "_updateRadius"
  ], 
  "bases": [
    "comp7_core.arena_components.comp7_core_equipment_component._Effect"
  ]
}

### comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect._getPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect._updateRadius

- Kind: method
- Signature: (self, root, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "root", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/arena_components/comp7_core_equipment_component.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.arena_components.comp7_light_equipment_component._Comp7LightAoeHealEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Comp7LightAoeHealEffect__comp7LightController", 
    "_modeController"
  ], 
  "bases": [
    "comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect"
  ]
}

### comp7_light.arena_components.comp7_light_equipment_component._Comp7LightAoeHealEffect._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component._Comp7LightAoeHealEffect"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__clear (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__onVehicleFeedbackReceived (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__updateAoeEffect (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent.activate (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent.deactivate (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- comp7_light.arena_components.comp7_light_equipment_component.Comp7LightEquipmentComponent — INHERITS → comp7_core.arena_components.comp7_core_equipment_component.Comp7CoreEquipmentComponent (Runtime class __bases__)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_PROPERTY → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_PROPERTY → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — DECLARES_PROPERTY → comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect._getPath (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect — DECLARES_METHOD → comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect._updateRadius (Runtime class dictionary)
- comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect — INHERITS → comp7_core.arena_components.comp7_core_equipment_component._Effect (Runtime class __bases__)
- comp7_light.arena_components.comp7_light_equipment_component._Comp7LightAoeHealEffect — DECLARES_PROPERTY → comp7_light.arena_components.comp7_light_equipment_component._Comp7LightAoeHealEffect._modeController (Runtime property descriptor)
- comp7_light.arena_components.comp7_light_equipment_component._Comp7LightAoeHealEffect — INHERITS → comp7_core.arena_components.comp7_core_equipment_component._AoeHealEffect (Runtime class __bases__)
- comp7_light.arena_components.comp7_light_equipment_component — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:45Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 35 relationships.
