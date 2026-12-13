# CustomEffectManager runtime API

- Module: CustomEffectManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:55Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### CustomEffectManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CustomEffectManager", 
    "CustomEffectManagerSystem", 
    "EffectSettings", 
    "IS_EDITOR", 
    "Math", 
    "PixieCache", 
    "TankNodeNames", 
    "_ENABLE_PIXIE_TRACKER", 
    "_ENABLE_VALUE_TRACKER", 
    "_ENABLE_VALUE_TRACKER_ENGINE", 
    "_VEHICLE_DIRECTION_THRESHOLD", 
    "absolute_import", 
    "getCorrectedMatKinds", 
    "isVehicleAttached", 
    "material_kinds", 
    "registerComponent", 
    "typing", 
    "weakref"
  ]
}

### CustomEffectManager.CustomEffectManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_CustomEffectManager__correctWaterNodes", 
    "_CustomEffectManager__createChassisCenterNodes", 
    "_CustomEffectManager__getScrollParams", 
    "_DRAW_ORDER_IDX", 
    "_LEFT_TRACK", 
    "_RIGHT_TRACK", 
    "activate", 
    "deactivate", 
    "destroy", 
    "disableDefaultSelectors", 
    "disableSelectors", 
    "domain", 
    "enable", 
    "enableSelectors", 
    "getParameter", 
    "onGearUp", 
    "remapNode", 
    "scheduleResetForEffect", 
    "setVehicle", 
    "setWheelsData", 
    "update", 
    "userVisible", 
    "variables", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CustomEffectManager.CustomEffectManager._CustomEffectManager__correctWaterNodes

- Kind: method
- Signature: (self, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager._CustomEffectManager__createChassisCenterNodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager._CustomEffectManager__getScrollParams

- Kind: method
- Signature: (trackScrolldelta, hasContact, matKindsUnderTrack, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager.disableDefaultSelectors

- Kind: method
- Signature: (self, disableChassis, disableHull)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager.disableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager.enableSelectors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager.getParameter

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager.onGearUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager.remapNode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager.scheduleResetForEffect

- Kind: method
- Signature: (self, varName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager.setWheelsData

- Kind: method
- Signature: (self, typeDescriptor, wheelsAnimator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager.update

- Kind: method
- Signature: (self, wheelsAnimator, engineState, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManager.variables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CustomEffectManager.CustomEffectManager"
}

### CustomEffectManager.CustomEffectManagerSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Activate", 
    "Deactivate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### CustomEffectManager.CustomEffectManagerSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.CustomEffectManagerSystem"
}

### CustomEffectManager.EffectSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "SETTINGS_NO", 
    "SETTING_DUST", 
    "SETTING_EXHAUST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CustomEffectManager.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### CustomEffectManager.PixieCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "decref", 
    "getPixie", 
    "incref", 
    "onPixieLoaded", 
    "pixieCache", 
    "pixiesCount", 
    "refCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CustomEffectManager.PixieCache.decref

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.PixieCache"
}

### CustomEffectManager.PixieCache.getPixie

- Kind: method
- Signature: (name, callbackData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.PixieCache"
}

### CustomEffectManager.PixieCache.incref

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.PixieCache"
}

### CustomEffectManager.PixieCache.onPixieLoaded

- Kind: method
- Signature: (pixieBG)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CustomEffectManager.PixieCache"
}

### CustomEffectManager.TankNodeNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### CustomEffectManager._ENABLE_PIXIE_TRACKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### CustomEffectManager._ENABLE_VALUE_TRACKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### CustomEffectManager._ENABLE_VALUE_TRACKER_ENGINE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### CustomEffectManager._VEHICLE_DIRECTION_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### CustomEffectManager.getCorrectedMatKinds

- Kind: function
- Signature: (terrainMatKind, waterSensor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CustomEffectManager.isVehicleAttached

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CustomEffectManager.registerComponent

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

- CustomEffectManager.CustomEffectManagerSystem — DECLARES_METHOD → CustomEffectManager.CustomEffectManagerSystem.update (Runtime class dictionary)
- CustomEffectManager.CustomEffectManagerSystem — INHERITS → CGF.System (Runtime class __bases__)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager._CustomEffectManager__correctWaterNodes (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager._CustomEffectManager__createChassisCenterNodes (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager._CustomEffectManager__getScrollParams (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager.activate (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager.deactivate (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager.destroy (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager.disableDefaultSelectors (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager.disableSelectors (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager.enable (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager.enableSelectors (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager.getParameter (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager.onGearUp (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager.remapNode (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager.scheduleResetForEffect (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager.setVehicle (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager.setWheelsData (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_METHOD → CustomEffectManager.CustomEffectManager.update (Runtime class dictionary)
- CustomEffectManager.CustomEffectManager — DECLARES_PROPERTY → CustomEffectManager.CustomEffectManager.variables (Runtime property descriptor)
- CustomEffectManager.CustomEffectManager — INHERITS → __builtin__.object (Runtime class __bases__)
- CustomEffectManager.EffectSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- CustomEffectManager.PixieCache — DECLARES_METHOD → CustomEffectManager.PixieCache.decref (Runtime class dictionary)
- CustomEffectManager.PixieCache — DECLARES_METHOD → CustomEffectManager.PixieCache.getPixie (Runtime class dictionary)
- CustomEffectManager.PixieCache — DECLARES_METHOD → CustomEffectManager.PixieCache.incref (Runtime class dictionary)
- CustomEffectManager.PixieCache — DECLARES_METHOD → CustomEffectManager.PixieCache.onPixieLoaded (Runtime class dictionary)
- CustomEffectManager.PixieCache — INHERITS → __builtin__.object (Runtime class __bases__)
- CustomEffectManager.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- CustomEffectManager — IMPORTS → BigWorld (Runtime module namespace reference)
- CustomEffectManager — IMPORTS → CGF (Runtime module namespace reference)
- CustomEffectManager — IMPORTS → Math (Runtime module namespace reference)
- CustomEffectManager — IMPORTS → material_kinds (Runtime module namespace reference)
- CustomEffectManager — IMPORTS → typing (Runtime module namespace reference)
- CustomEffectManager — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:08Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 34 relationships.
