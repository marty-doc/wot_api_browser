# comp7_light.gui.prb_control.entities.pre_queue.permissions runtime API

- Module: comp7_light.gui.prb_control.entities.pre_queue.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:49Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### comp7_light.gui.prb_control.entities.pre_queue.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Comp7LightPermissions", 
    "IComp7LightController", 
    "PreQueuePermissions", 
    "absolute_import", 
    "dependency"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.Comp7LightPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7LightPermissions__comp7LightController", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.Comp7LightPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.Comp7LightPermissions"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController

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

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions"
}

### comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.prb_control.entities.pre_queue.permissions.Comp7LightPermissions — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.Comp7LightPermissions.canCreateSquad (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.Comp7LightPermissions — INHERITS → gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions — DECLARES_METHOD → comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.permissions — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:49Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 28 relationships.
