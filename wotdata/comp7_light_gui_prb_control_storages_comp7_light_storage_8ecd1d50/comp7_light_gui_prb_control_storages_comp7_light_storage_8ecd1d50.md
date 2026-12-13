# comp7_light.gui.prb_control.storages.comp7_light_storage runtime API

- Module: comp7_light.gui.prb_control.storages.comp7_light_storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:50Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### comp7_light.gui.prb_control.storages.comp7_light_storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 4, 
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
  "attribute_count": 8, 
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
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.Comp7LightStorage"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController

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
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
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
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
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
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.IComp7LightController"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.release

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage"
}

### comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.prb_control.storages.comp7_light_storage.SessionStorage"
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

- 2026-12-12T22:39:50Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 35 relationships.
