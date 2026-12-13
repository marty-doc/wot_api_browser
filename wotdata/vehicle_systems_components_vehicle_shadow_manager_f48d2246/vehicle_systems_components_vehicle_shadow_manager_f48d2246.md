# vehicle_systems.components.vehicle_shadow_manager runtime API

- Module: vehicle_systems.components.vehicle_shadow_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:26Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### vehicle_systems.components.vehicle_shadow_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CTRL_MODE_NAME", 
    "VehicleShadowManager", 
    "VehicleShadowSystem", 
    "absolute_import", 
    "registerComponent"
  ]
}

### vehicle_systems.components.vehicle_shadow_manager.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "activate", 
    "changeCameraMode", 
    "changePlayerTarget", 
    "deactivate", 
    "domain", 
    "reattachCompoundModel", 
    "registerCompoundModel", 
    "unregisterCompoundModel", 
    "updatePlayerTarget", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager"
}

### vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.changeCameraMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager"
}

### vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.changePlayerTarget

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager"
}

### vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager"
}

### vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.reattachCompoundModel

- Kind: method
- Signature: (self, vehicle, oldCompoundModel, newCompoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager"
}

### vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.registerCompoundModel

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager"
}

### vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.unregisterCompoundModel

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager"
}

### vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.updatePlayerTarget

- Kind: method
- Signature: (self, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager"
}

### vehicle_systems.components.vehicle_shadow_manager.VehicleShadowSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ManagerActivated", 
    "ManagerDeactivated", 
    "Reactions", 
    "_VehicleShadowSystem__activateManager", 
    "_VehicleShadowSystem__deactivateManager", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.vehicle_shadow_manager.VehicleShadowSystem._VehicleShadowSystem__activateManager

- Kind: method
- Signature: (self, manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_shadow_manager.VehicleShadowSystem"
}

### vehicle_systems.components.vehicle_shadow_manager.VehicleShadowSystem._VehicleShadowSystem__deactivateManager

- Kind: method
- Signature: (self, manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_shadow_manager.VehicleShadowSystem"
}

### vehicle_systems.components.vehicle_shadow_manager.VehicleShadowSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_shadow_manager.VehicleShadowSystem"
}

### vehicle_systems.components.vehicle_shadow_manager.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicle_systems.components.vehicle_shadow_manager.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.activate (Runtime class dictionary)
- vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.changeCameraMode (Runtime class dictionary)
- vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.changePlayerTarget (Runtime class dictionary)
- vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.deactivate (Runtime class dictionary)
- vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.reattachCompoundModel (Runtime class dictionary)
- vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.registerCompoundModel (Runtime class dictionary)
- vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.unregisterCompoundModel (Runtime class dictionary)
- vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager — DECLARES_METHOD → vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager.updatePlayerTarget (Runtime class dictionary)
- vehicle_systems.components.vehicle_shadow_manager.VehicleShadowManager — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_shadow_manager.VehicleShadowSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_shadow_manager.VehicleShadowSystem._VehicleShadowSystem__activateManager (Runtime class dictionary)
- vehicle_systems.components.vehicle_shadow_manager.VehicleShadowSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_shadow_manager.VehicleShadowSystem._VehicleShadowSystem__deactivateManager (Runtime class dictionary)
- vehicle_systems.components.vehicle_shadow_manager.VehicleShadowSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_shadow_manager.VehicleShadowSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_shadow_manager.VehicleShadowSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_shadow_manager — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.components.vehicle_shadow_manager — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:26Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 16 relationships.
