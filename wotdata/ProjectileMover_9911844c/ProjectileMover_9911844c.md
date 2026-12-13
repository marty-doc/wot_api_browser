# ProjectileMover runtime API

- Module: ProjectileMover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:26Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### ProjectileMover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CTRL_MODE_NAME", 
    "ColliderTypes", 
    "EntityCollisionData", 
    "FlockManager", 
    "INVALID_EFFECT_INDEX", 
    "Math", 
    "ProjectileMover", 
    "TRIGGER_TYPE", 
    "TankPartNames", 
    "TrajectoryDrawer", 
    "TriggersManager", 
    "absolute_import", 
    "collideDynamic", 
    "collideDynamicAndStatic", 
    "collideVehiclesAndStaticScene", 
    "constants", 
    "gEffectsDisabled", 
    "game_events", 
    "helpers", 
    "ownVehicleGunShotPositionGetter"
  ]
}

### ProjectileMover.CTRL_MODE_NAME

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

### ProjectileMover.ColliderTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DYNAMIC_COLLIDER", 
    "DYNAMIC_FLAG", 
    "HANGAR_FLAG", 
    "HANGAR_PLAYER_VEHICLE_COLLIDER", 
    "HANGAR_VEHICLE_COLLIDER", 
    "PLATOON_VEHICLE_COLLIDER", 
    "PLAYER_FLAG", 
    "PLAYER_VEHICLE_COLLIDER", 
    "TANK_FLAG", 
    "VEHICLE_COLLIDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ProjectileMover.EntityCollisionData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EntityCollisionData__isVehicle", 
    "armor", 
    "entity", 
    "hitAngleCos", 
    "isVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ProjectileMover.EntityCollisionData.isVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.EntityCollisionData"
}

### ProjectileMover.INVALID_EFFECT_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### ProjectileMover.ProjectileMover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ProjectileMover__AUTO_SCALE_DISTANCE", 
    "_ProjectileMover__PROJECTILE_HIDING_TIME", 
    "_ProjectileMover__PROJECTILE_TIME_AFTER_DEATH", 
    "_ProjectileMover__START_POINT_MAX_DIFF", 
    "_ProjectileMover__addExplosionEffect", 
    "_ProjectileMover__addWaterRipples", 
    "_ProjectileMover__delProjectile", 
    "_ProjectileMover__deleteProjectile", 
    "_ProjectileMover__killProjectile", 
    "_ProjectileMover__notifyProjectileHit", 
    "_ProjectileMover__onCameraChanged", 
    "add", 
    "destroy", 
    "explode", 
    "hide", 
    "hold", 
    "setPause", 
    "setSpaceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ProjectileMover.ProjectileMover._ProjectileMover__addExplosionEffect

- Kind: method
- Signature: (self, position, proj, velocityDir, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.ProjectileMover"
}

### ProjectileMover.ProjectileMover._ProjectileMover__addWaterRipples

- Kind: method
- Signature: (self, position, rippleDiameter, ripplesLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.ProjectileMover"
}

### ProjectileMover.ProjectileMover._ProjectileMover__delProjectile

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.ProjectileMover"
}

### ProjectileMover.ProjectileMover._ProjectileMover__deleteProjectile

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.ProjectileMover"
}

### ProjectileMover.ProjectileMover._ProjectileMover__killProjectile

- Kind: method
- Signature: (self, shotID, position, impactVelDir, velocity, deathType, explode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.ProjectileMover"
}

### ProjectileMover.ProjectileMover._ProjectileMover__notifyProjectileHit

- Kind: method
- Signature: (self, hitPosition, proj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.ProjectileMover"
}

### ProjectileMover.ProjectileMover._ProjectileMover__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.ProjectileMover"
}

### ProjectileMover.ProjectileMover.add

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.ProjectileMover"
}

### ProjectileMover.ProjectileMover.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.ProjectileMover"
}

### ProjectileMover.ProjectileMover.explode

- Kind: method
- Signature: (self, shotID, effectsDescr, prefabEffIndex, effectMaterial, shellType, caliber, endPoint, velocityDir, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.ProjectileMover"
}

### ProjectileMover.ProjectileMover.hide

- Kind: method
- Signature: (self, shotID, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.ProjectileMover"
}

### ProjectileMover.ProjectileMover.hold

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.ProjectileMover"
}

### ProjectileMover.ProjectileMover.setPause

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.ProjectileMover"
}

### ProjectileMover.ProjectileMover.setSpaceID

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.ProjectileMover"
}

### ProjectileMover.TRIGGER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "AIM", 
    "AIM_AT_VEHICLE", 
    "AREA", 
    "AUTO_AIM_AT_VEHICLE", 
    "CTRL_MODE_CHANGE", 
    "CURRENT_VEHICLE_AREA", 
    "PLAYER_CONTINUOUS_BURST_START", 
    "PLAYER_CONTINUOUS_BURST_STOP", 
    "PLAYER_DETECT_ENEMY", 
    "PLAYER_DEVICE_CRITICAL", 
    "PLAYER_DISCRETE_SHOOT", 
    "PLAYER_ENTER_SPG_SNIPER_MODE", 
    "PLAYER_ENTER_SPG_STRATEGIC_MODE", 
    "PLAYER_LEAVE_SPG_MODE", 
    "PLAYER_MOVE", 
    "PLAYER_RECEIVE_DAMAGE", 
    "PLAYER_SHOT_HIT", 
    "PLAYER_SHOT_MISSED", 
    "PLAYER_TANKMAN_SHOOTED", 
    "PLAYER_USED_AOE_EQUIPMENT", 
    "PLAYER_VEHICLE_IN_FIRE", 
    "PLAYER_VEHICLE_OBSERVED", 
    "PLAYER_VEHICLE_ON_SOFT_TERRAIN", 
    "PLAYER_VEHICLE_TRACKS_DAMAGED", 
    "SHOW_TRACER", 
    "SIXTH_SENSE", 
    "SNIPER_MODE", 
    "STUN", 
    "VEHICLE_DESTROYED", 
    "VEHICLE_VISUAL_VISIBILITY_CHANGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ProjectileMover.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ProjectileMover.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.TankPartNames"
}

### ProjectileMover.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.TankPartNames"
}

### ProjectileMover.TrajectoryDrawer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_TrajectoryDrawer__impl", 
    "addProjectile", 
    "destroy", 
    "removeProjectile"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ProjectileMover.TrajectoryDrawer.addProjectile

- Kind: method
- Signature: (self, shotID, attackerID, startPoint, velocity, gravity, maxDistance, isOwnShot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.TrajectoryDrawer"
}

### ProjectileMover.TrajectoryDrawer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.TrajectoryDrawer"
}

### ProjectileMover.TrajectoryDrawer.removeProjectile

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ProjectileMover.TrajectoryDrawer"
}

### ProjectileMover.collideDynamic

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ProjectileMover.collideDynamicAndStatic

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ProjectileMover.collideVehiclesAndStaticScene

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ProjectileMover.gEffectsDisabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ProjectileMover.ownVehicleGunShotPositionGetter

- Kind: function
- Signature: ()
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

- ProjectileMover.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- ProjectileMover.ColliderTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- ProjectileMover.EntityCollisionData — DECLARES_METHOD → ProjectileMover.EntityCollisionData.isVehicle (Runtime class dictionary)
- ProjectileMover.EntityCollisionData — INHERITS → __builtin__.object (Runtime class __bases__)
- ProjectileMover.ProjectileMover — DECLARES_METHOD → ProjectileMover.ProjectileMover._ProjectileMover__addExplosionEffect (Runtime class dictionary)
- ProjectileMover.ProjectileMover — DECLARES_METHOD → ProjectileMover.ProjectileMover._ProjectileMover__addWaterRipples (Runtime class dictionary)
- ProjectileMover.ProjectileMover — DECLARES_METHOD → ProjectileMover.ProjectileMover._ProjectileMover__delProjectile (Runtime class dictionary)
- ProjectileMover.ProjectileMover — DECLARES_METHOD → ProjectileMover.ProjectileMover._ProjectileMover__deleteProjectile (Runtime class dictionary)
- ProjectileMover.ProjectileMover — DECLARES_METHOD → ProjectileMover.ProjectileMover._ProjectileMover__killProjectile (Runtime class dictionary)
- ProjectileMover.ProjectileMover — DECLARES_METHOD → ProjectileMover.ProjectileMover._ProjectileMover__notifyProjectileHit (Runtime class dictionary)
- ProjectileMover.ProjectileMover — DECLARES_METHOD → ProjectileMover.ProjectileMover._ProjectileMover__onCameraChanged (Runtime class dictionary)
- ProjectileMover.ProjectileMover — DECLARES_METHOD → ProjectileMover.ProjectileMover.add (Runtime class dictionary)
- ProjectileMover.ProjectileMover — DECLARES_METHOD → ProjectileMover.ProjectileMover.destroy (Runtime class dictionary)
- ProjectileMover.ProjectileMover — DECLARES_METHOD → ProjectileMover.ProjectileMover.explode (Runtime class dictionary)
- ProjectileMover.ProjectileMover — DECLARES_METHOD → ProjectileMover.ProjectileMover.hide (Runtime class dictionary)
- ProjectileMover.ProjectileMover — DECLARES_METHOD → ProjectileMover.ProjectileMover.hold (Runtime class dictionary)
- ProjectileMover.ProjectileMover — DECLARES_METHOD → ProjectileMover.ProjectileMover.setPause (Runtime class dictionary)
- ProjectileMover.ProjectileMover — DECLARES_METHOD → ProjectileMover.ProjectileMover.setSpaceID (Runtime class dictionary)
- ProjectileMover.ProjectileMover — INHERITS → __builtin__.object (Runtime class __bases__)
- ProjectileMover.TRIGGER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- ProjectileMover.TankPartNames — DECLARES_METHOD → ProjectileMover.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- ProjectileMover.TankPartNames — DECLARES_METHOD → ProjectileMover.TankPartNames.getIdx (Runtime class dictionary)
- ProjectileMover.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- ProjectileMover.TrajectoryDrawer — DECLARES_METHOD → ProjectileMover.TrajectoryDrawer.addProjectile (Runtime class dictionary)
- ProjectileMover.TrajectoryDrawer — DECLARES_METHOD → ProjectileMover.TrajectoryDrawer.destroy (Runtime class dictionary)
- ProjectileMover.TrajectoryDrawer — DECLARES_METHOD → ProjectileMover.TrajectoryDrawer.removeProjectile (Runtime class dictionary)
- ProjectileMover.TrajectoryDrawer — INHERITS → __builtin__.object (Runtime class __bases__)
- ProjectileMover — IMPORTS → BigWorld (Runtime module namespace reference)
- ProjectileMover — IMPORTS → CGF (Runtime module namespace reference)
- ProjectileMover — IMPORTS → FlockManager (Runtime module namespace reference)
- ProjectileMover — IMPORTS → Math (Runtime module namespace reference)
- ProjectileMover — IMPORTS → TriggersManager (Runtime module namespace reference)
- ProjectileMover — IMPORTS → cgf_modules.game_events (Runtime module namespace reference)
- ProjectileMover — IMPORTS → constants (Runtime module namespace reference)
- ProjectileMover — IMPORTS → helpers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:26Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 35 relationships.
