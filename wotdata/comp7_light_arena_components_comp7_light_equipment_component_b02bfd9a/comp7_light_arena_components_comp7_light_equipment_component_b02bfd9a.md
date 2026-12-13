# comp7_light.arena_components.comp7_light_equipment_component runtime API

- Module: comp7_light.arena_components.comp7_light_equipment_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:29Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### comp7_light.arena_components.comp7_light_equipment_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "attribute_count": 10, 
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
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent"
}

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent"
}

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent._Comp7CoreEquipmentComponent__updateAoeEffect

- Kind: method
- Signature: (self, eventID, vehicleID, value, effectClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent"
}

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent"
}

### comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.Comp7CoreEquipmentComponent"
}

### comp7_light.arena_components.comp7_light_equipment_component.Comp7LightEquipmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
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
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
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
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component.IComp7LightController"
}

### comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect"
}

### comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect._updateRadius

- Kind: method
- Signature: (self, root, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.arena_components.comp7_light_equipment_component._AoeHealEffect"
}

### comp7_light.arena_components.comp7_light_equipment_component._Comp7LightAoeHealEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

- 2026-12-12T22:39:29Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 35 relationships.
