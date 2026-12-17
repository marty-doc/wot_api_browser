# battleground.simulated_scene runtime API

- Module: battleground.simulated_scene
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:44Z
- Symbols: 204
- Resources: 0

## Runtime symbols

### battleground.simulated_scene

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "ANIMATION_DURATION_BEFORE_SHOT", 
    "ANIMATION_REAL_TIME_DURATION", 
    "AreaDestructibles", 
    "BigWorld", 
    "CGF", 
    "CallbackPauseManager", 
    "CombatEquipmentManager", 
    "DATA_POINTS_AMOUNT", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "DamageFromShotDecoder", 
    "EffectsController", 
    "Event", 
    "GunInstallationSlot", 
    "IMapActivities", 
    "Math", 
    "PostEffectSettings", 
    "SHELL_TYPES", 
    "Sequence", 
    "SequencePauseComponent", 
    "SequenceSnapshotComponent", 
    "SimulatedScene", 
    "SimulatedVehicle", 
    "SimulatedVehicleType", 
    "SimulationAnimator", 
    "SimulationMovementData", 
    "SimulationMovementTracker", 
    "StateSwitcherComponent", 
    "TankPartNames", 
    "TimeDeltaMeter", 
    "VEHICLE_CLASS_NAME", 
    "VehicleSequenceParamsAttachedComponent", 
    "_ANIMATION_DISTANCE_UPPER_LIMIT", 
    "_ANIMATION_EASING_CURVE", 
    "_GAMEPLAY_ENTITIES_TO_HIDE", 
    "_SimulationTimeScale", 
    "_calculateWorldHitPoint", 
    "_logger", 
    "_updateDynAttachments", 
    "absolute_import", 
    "decimal_round", 
    "dependency", 
    "division", 
    "logging", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "noexcept", 
    "postLowChargeShotInitialEvent", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### battleground.simulated_scene.ANIMATION_DURATION_BEFORE_SHOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battleground.simulated_scene.ANIMATION_REAL_TIME_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battleground.simulated_scene.CallbackPauseManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackPauseManager__addDelayedCallback", 
    "_CallbackPauseManager__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "pauseCallbacks", 
    "resumeCallbacks", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### battleground.simulated_scene.CallbackPauseManager._CallbackPauseManager__addDelayedCallback

- Kind: method
- Signature: (self, delay, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delay", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battleground.simulated_scene.CallbackPauseManager._CallbackPauseManager__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battleground.simulated_scene.CallbackPauseManager.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CallbackPauseManager.delayCallback

- Kind: method
- Signature: (self, delay, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delay", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battleground.simulated_scene.CallbackPauseManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CallbackPauseManager.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CallbackPauseManager.pauseCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CallbackPauseManager.resumeCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CallbackPauseManager.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_CombatEquipmentManager__calcBombsDistribution", 
    "_CombatEquipmentManager__delayedAreaDestroy", 
    "_CombatEquipmentManager__showMarkerCallback", 
    "_CombatEquipmentManager__triggerOnCombatEquipmentShot", 
    "createEquipmentSelectedArea", 
    "guiSessionProvider", 
    "handleKey", 
    "lastSmokeInfo", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCombatEquipmentShotLaunched", 
    "onSmoke", 
    "setEquipmentApplicationPoint", 
    "setGUIVisible", 
    "setVFXVisible", 
    "showCarpetBombing", 
    "showHittingArea", 
    "testArtyStrike", 
    "updatePlaneTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__calcBombsDistribution

- Kind: method
- Signature: (bombsCnt, areaWidth, areaLength)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bombsCnt", 
      "areaWidth", 
      "areaLength"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__delayedAreaDestroy

- Kind: method
- Signature: (self, areaUID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaUID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__showMarkerCallback

- Kind: method
- Signature: (self, eq, pos, direction, time, areaUID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "eq", 
      "pos", 
      "direction", 
      "time", 
      "areaUID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__triggerOnCombatEquipmentShot

- Kind: method
- Signature: (self, eventName, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager.createEquipmentSelectedArea

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "pos", 
      "direction", 
      "equipment", 
      "areaSize"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager.lastSmokeInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

### battleground.simulated_scene.CombatEquipmentManager.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager.onCombatEquipmentShotLaunched

- Kind: method
- Signature: (self, equipmentID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "equipmentID", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager.onSmoke

- Kind: method
- Signature: (self, smokeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "smokeInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager.setEquipmentApplicationPoint

- Kind: method
- Signature: (self, equipmentID, point, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "equipmentID", 
      "point", 
      "direction"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager.setVFXVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager.showCarpetBombing

- Kind: method
- Signature: (self, equipmentID, pos, direction, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "equipmentID", 
      "pos", 
      "direction", 
      "time"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager.showHittingArea

- Kind: method
- Signature: (self, equipmentID, pos, direction, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "equipmentID", 
      "pos", 
      "direction", 
      "time"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager.testArtyStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "strikeID", 
      "offset"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "33", 
      "<default:Math.Vector3>"
    ], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.CombatEquipmentManager.updatePlaneTrajectory

- Kind: method
- Signature: (self, planeTrajectory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "planeTrajectory"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/CombatEquipmentManager.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.DATA_POINTS_AMOUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battleground.simulated_scene.DEFAULT_GUN_INSTALLATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battleground.simulated_scene.DamageFromShotDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ShotPoint", 
    "_ENCODED_SEGMENT_BITS", 
    "_PRIMARY_COLLISION_INDEX", 
    "collideHitPoint", 
    "convertComponentIndex", 
    "convertDynCollisionToParentCtx", 
    "encodeHitPoint", 
    "getNetworkIDFromEncodedHitPoint", 
    "getPartIndexByNetworkID", 
    "getPartName", 
    "hasDamaged", 
    "parseDamageStickerHitPoint", 
    "parseHitPoint", 
    "parseHitPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.simulated_scene.DamageFromShotDecoder.collideHitPoint

- Kind: method
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "compIdx", 
      "startPoint", 
      "endPoint", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.DamageFromShotDecoder.convertComponentIndex

- Kind: method
- Signature: (compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "compIdx", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Kind: method
- Signature: (cls, collisionRes, compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "collisionRes", 
      "compIdx", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.DamageFromShotDecoder.encodeHitPoint

- Kind: method
- Signature: (cls, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "hitPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Kind: method
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.DamageFromShotDecoder.getPartIndexByNetworkID

- Kind: method
- Signature: (cls, spaceID, networkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "spaceID", 
      "networkID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.DamageFromShotDecoder.getPartName

- Kind: method
- Signature: (partIndex, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partIndex", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.DamageFromShotDecoder.hasDamaged

- Kind: method
- Signature: (vehicleHitEffectCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleHitEffectCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.DamageFromShotDecoder.parseDamageStickerHitPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "hitPoint", 
      "collisions", 
      "segLength"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.DamageFromShotDecoder.parseHitPoint

- Kind: method
- Signature: (cls, hitPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "hitPoint", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.DamageFromShotDecoder.parseHitPoints

- Kind: method
- Signature: (cls, hitPoints, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "hitPoints", 
      "collisionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VehicleEffects.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.EffectsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_EffectsController__getLoadCallback", 
    "_EffectsController__removeEdgeDrawer", 
    "_EffectsController__removeGameObjects", 
    "_EffectsController__setTransformToGameObject", 
    "_EffectsController__spawnExplosionSphere", 
    "_EffectsController__spawnHitCone", 
    "_EffectsController__spawnImpactPoint", 
    "_EffectsController__spawnImpactZone", 
    "_EffectsController__spawnShellTrajectory", 
    "_EffectsController__spawnSpacedArmorImpactPoint", 
    "_EffectsController__spawnSpacedArmorLine", 
    "destroy", 
    "displayKillCamEffects", 
    "hideEdges"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### battleground.simulated_scene.EffectsController._EffectsController__getLoadCallback

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.EffectsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.EffectsController._EffectsController__removeEdgeDrawer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.EffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.EffectsController._EffectsController__removeGameObjects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.EffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.EffectsController._EffectsController__setTransformToGameObject

- Kind: method
- Signature: (pending, queue, scale, rotationYPR, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.EffectsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "pending", 
      "queue", 
      "scale", 
      "rotationYPR", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.EffectsController._EffectsController__spawnExplosionSphere

- Kind: method
- Signature: (self, position, radius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.EffectsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "radius"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.EffectsController._EffectsController__spawnHitCone

- Kind: method
- Signature: (self, hitPosition, originPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.EffectsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hitPosition", 
      "originPosition"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.EffectsController._EffectsController__spawnImpactPoint

- Kind: method
- Signature: (self, hitPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.EffectsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitPosition"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.EffectsController._EffectsController__spawnImpactZone

- Kind: method
- Signature: (self, segments, vehicleAppearance, maxComponentIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.EffectsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "segments", 
      "vehicleAppearance", 
      "maxComponentIndex"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.EffectsController._EffectsController__spawnShellTrajectory

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.EffectsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "points", 
      "isSpgShot", 
      "isRicochet"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.EffectsController._EffectsController__spawnSpacedArmorImpactPoint

- Kind: method
- Signature: (self, hitPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.EffectsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitPosition"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.EffectsController._EffectsController__spawnSpacedArmorLine

- Kind: method
- Signature: (self, originPosition, hitPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.EffectsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "originPosition", 
      "hitPosition"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.EffectsController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.EffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.EffectsController.displayKillCamEffects

- Kind: method
- Signature: (self, vehicleAppearance, maxComponentIndex, hasProjectilePierced, hasNonPiercedDamage, isSPG, isSpotted, isShellHE, explosionRadius, trajectoryPoints, segments, impactPoint, isRicochet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.EffectsController", 
  "signature_details": {
    "arg_count": 13, 
    "argument_names": [
      "self", 
      "vehicleAppearance", 
      "maxComponentIndex", 
      "hasProjectilePierced", 
      "hasNonPiercedDamage", 
      "isSPG", 
      "isSpotted", 
      "isShellHE", 
      "explosionRadius", 
      "trajectoryPoints", 
      "segments", 
      "impactPoint", 
      "isRicochet"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.EffectsController.hideEdges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.EffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/kill_cam_visuals.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.GunInstallationSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_GunInstallationSlot__collectObjectSlots", 
    "_GunInstallationSlot__objectSlots", 
    "getPartSlotNameByIndex", 
    "getSlotPrefabs", 
    "gun", 
    "installationIndex", 
    "isMainInstallation", 
    "isMainInstallationIndex", 
    "objectSlots", 
    "partSlotName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.simulated_scene.GunInstallationSlot._GunInstallationSlot__collectObjectSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.GunInstallationSlot.getPartSlotNameByIndex

- Kind: method
- Signature: (cls, installationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "installationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.GunInstallationSlot.getSlotPrefabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.GunInstallationSlot.isMainInstallation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.GunInstallationSlot.isMainInstallationIndex

- Kind: method
- Signature: (cls, installationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "installationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.GunInstallationSlot.objectSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.GunInstallationSlot"
}

### battleground.simulated_scene.GunInstallationSlot.partSlotName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.GunInstallationSlot"
}

### battleground.simulated_scene.IMapActivities

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "generateOfflineActivities", 
    "setPauseVisuals", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.simulated_scene.IMapActivities.generateOfflineActivities

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.IMapActivities", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "spacePath", 
      "usePossibility"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/map_activities.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.IMapActivities.setPauseVisuals

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.IMapActivities", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPause"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/map_activities.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.IMapActivities.start

- Kind: method
- Signature: (self, name, targetTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.IMapActivities", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "targetTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/map_activities.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.IMapActivities.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.IMapActivities", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/map_activities.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.PostEffectSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PostEffectSettings(contrast, saturation, vignette)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "contrast", 
    "saturation", 
    "vignette"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battleground.simulated_scene.PostEffectSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.PostEffectSettings", 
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

### battleground.simulated_scene.PostEffectSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PostEffectSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.PostEffectSettings", 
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

### battleground.simulated_scene.PostEffectSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PostEffectSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.PostEffectSettings", 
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

### battleground.simulated_scene.PostEffectSettings.contrast

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.PostEffectSettings"
}

### battleground.simulated_scene.PostEffectSettings.saturation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.PostEffectSettings"
}

### battleground.simulated_scene.PostEffectSettings.vignette

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.PostEffectSettings"
}

### battleground.simulated_scene.SHELL_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HIGH_EXPLOSIVE", 
    "HIGH_EXPLOSIVE_LEGACY_NO_STUN", 
    "HIGH_EXPLOSIVE_LEGACY_STUN", 
    "HIGH_EXPLOSIVE_MODERN", 
    "HOLLOW_CHARGE", 
    "IMPROVED_POSTFIX", 
    "SMOKE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.simulated_scene.Sequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "DEFAULT_LAYER_IDX", 
    "Paused", 
    "Running", 
    "State", 
    "Stopped", 
    "TRANSITION_LAYER_IDX", 
    "TRANSITION_LAYER_NAME", 
    "activeLayerIdx", 
    "activeLayerName", 
    "addPauseReaction", 
    "addStartReaction", 
    "addStopReaction", 
    "duration", 
    "getDurationByLayerName", 
    "layerNames", 
    "pause", 
    "removePauseReaction", 
    "removeStartReaction", 
    "removeStopReaction", 
    "requestLayerChange", 
    "requestLayerChangeByName", 
    "requestTime", 
    "speed", 
    "start", 
    "state", 
    "stop", 
    "syncSubSequences", 
    "time", 
    "transition"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### battleground.simulated_scene.Sequence.activeLayerIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

### battleground.simulated_scene.Sequence.activeLayerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

### battleground.simulated_scene.Sequence.addPauseReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.Sequence.addStartReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.Sequence.addStopReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.Sequence.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

### battleground.simulated_scene.Sequence.getDurationByLayerName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.Sequence.layerNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

### battleground.simulated_scene.Sequence.pause

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pause(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pause(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.Sequence.removePauseReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.Sequence.removeStartReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.Sequence.removeStopReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.Sequence.requestLayerChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.Sequence.requestLayerChangeByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.Sequence.requestTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestTime(self: GenericComponents.Sequence, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestTime(self: GenericComponents.Sequence, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.Sequence.speed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

### battleground.simulated_scene.Sequence.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.Sequence.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

### battleground.simulated_scene.Sequence.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.Sequence.syncSubSequences

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

syncSubSequences(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "syncSubSequences(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.Sequence.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

### battleground.simulated_scene.Sequence.transition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

### battleground.simulated_scene.SequencePauseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.simulated_scene.SequenceSnapshotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.simulated_scene.SimulatedScene

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_PostEffectsManager", 
    "_SimulatedScene__createSimulatedVehicle", 
    "_SimulatedScene__createSimulatedVehicles", 
    "_SimulatedScene__getMechanicsInfo", 
    "_SimulatedScene__getTurretAndGunLimits", 
    "_SimulatedScene__hideGameplayEntities", 
    "_SimulatedScene__isAttackerSPG", 
    "_SimulatedScene__isVehicleAnimationInProgress", 
    "_SimulatedScene__onAnimatorFinished", 
    "_SimulatedScene__onSimulatedSceneEnded", 
    "_SimulatedScene__pauseParticlesAndEffects", 
    "_SimulatedScene__pauseSequences", 
    "_SimulatedScene__prepareAnimations", 
    "_SimulatedScene__showGameplayEntities", 
    "_SimulatedScene__simulatedVehiclesAppearanceReady", 
    "_SimulatedScene__truncateMovementData", 
    "create", 
    "destroy", 
    "disableScene", 
    "displayEffects", 
    "enableScene", 
    "getMovementData", 
    "hideEdgeEffects", 
    "pauseOrResumeAnimations", 
    "saveKillSnapshot", 
    "setPendingShotID", 
    "simulatedKillerID", 
    "simulatedVictimID", 
    "startAnimations", 
    "updateParticlesTimeScale", 
    "updateVehicleEntities", 
    "vehicleLoaded"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.simulated_scene.SimulatedScene._SimulatedScene__createSimulatedVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "simulatedData", 
      "isPlayerVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene._SimulatedScene__createSimulatedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene._SimulatedScene__getMechanicsInfo

- Kind: method
- Signature: (self, simVehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "simVehID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 578, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene._SimulatedScene__getTurretAndGunLimits

- Kind: method
- Signature: (self, simVeh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "simVeh"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene._SimulatedScene__hideGameplayEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene._SimulatedScene__isAttackerSPG

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene._SimulatedScene__isVehicleAnimationInProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene._SimulatedScene__onAnimatorFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene._SimulatedScene__onSimulatedSceneEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene._SimulatedScene__pauseParticlesAndEffects

- Kind: method
- Signature: (isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isPause"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene._SimulatedScene__pauseSequences

- Kind: method
- Signature: (self, isPaused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPaused"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene._SimulatedScene__prepareAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene._SimulatedScene__showGameplayEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene._SimulatedScene__simulatedVehiclesAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene._SimulatedScene__truncateMovementData

- Kind: method
- Signature: (self, movementDataT0, movementDataT1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "movementDataT0", 
      "movementDataT1"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene.disableScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene.displayEffects

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene.enableScene

- Kind: method
- Signature: (self, rawSimulationData, trajectoryPoints, killerIsSpotted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rawSimulationData", 
      "trajectoryPoints", 
      "killerIsSpotted"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene.getMovementData

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene.hideEdgeEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene.pauseOrResumeAnimations

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPause"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene.saveKillSnapshot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene.setPendingShotID

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene.simulatedKillerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

### battleground.simulated_scene.SimulatedScene.simulatedVictimID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

### battleground.simulated_scene.SimulatedScene.startAnimations

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene.updateParticlesTimeScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPause"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene.updateVehicleEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedScene.vehicleLoaded

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulatedVehicleType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ATTACKER", 
    "PLAYER", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.simulated_scene.SimulationAnimator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SimulationAnimator__TIME_SCALE", 
    "_SimulationAnimator__initSection", 
    "_SimulationAnimator__onFinish", 
    "_SimulationAnimator__setVehiclePosition", 
    "_SimulationAnimator__startSection", 
    "_SimulationAnimator__stopTick", 
    "_SimulationAnimator__updateTrackAndWheelScroll", 
    "destroy", 
    "finish", 
    "isInProcess", 
    "pause", 
    "reset", 
    "setTimeScale", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackPauseManager", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

### battleground.simulated_scene.SimulationAnimator._SimulationAnimator__initSection

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationAnimator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationAnimator._SimulationAnimator__onFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationAnimator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationAnimator._SimulationAnimator__setVehiclePosition

- Kind: method
- Signature: (self, position, direction, turretYaw, gunPitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationAnimator", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "direction", 
      "turretYaw", 
      "gunPitch"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationAnimator._SimulationAnimator__startSection

- Kind: method
- Signature: (self, p0, p1, r0, r1, tY0, tY1, gP0, gP1, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationAnimator", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "p0", 
      "p1", 
      "r0", 
      "r1", 
      "tY0", 
      "tY1", 
      "gP0", 
      "gP1", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 795, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationAnimator._SimulationAnimator__stopTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationAnimator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationAnimator._SimulationAnimator__updateTrackAndWheelScroll

- Kind: method
- Signature: (self, leftScroll, rightScroll)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationAnimator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftScroll", 
      "rightScroll"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationAnimator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationAnimator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationAnimator.finish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationAnimator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationAnimator.isInProcess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationAnimator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationAnimator.pause

- Kind: method
- Signature: (self, isInPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationAnimator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInPause"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationAnimator.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationAnimator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationAnimator.setTimeScale

- Kind: method
- Signature: (self, timeScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationAnimator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeScale"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationAnimator.start

- Kind: method
- Signature: (self, vehicle, movementData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationAnimator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "movementData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationAnimator.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationAnimator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationAnimator.tick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationAnimator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battleground.simulated_scene.SimulationMovementData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SimulationMovementData(duration, position, direction, turretYaw, gunPitch, trackState)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "direction", 
    "duration", 
    "gunPitch", 
    "position", 
    "trackState", 
    "turretYaw"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battleground.simulated_scene.SimulationMovementData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementData", 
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

### battleground.simulated_scene.SimulationMovementData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SimulationMovementData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementData", 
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

### battleground.simulated_scene.SimulationMovementData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SimulationMovementData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementData", 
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

### battleground.simulated_scene.SimulationMovementData.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulationMovementData"
}

### battleground.simulated_scene.SimulationMovementData.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulationMovementData"
}

### battleground.simulated_scene.SimulationMovementData.gunPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulationMovementData"
}

### battleground.simulated_scene.SimulationMovementData.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulationMovementData"
}

### battleground.simulated_scene.SimulationMovementData.trackState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulationMovementData"
}

### battleground.simulated_scene.SimulationMovementData.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulationMovementData"
}

### battleground.simulated_scene.SimulationMovementTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_SimulationMovementTracker__MAX_TIME_TILL_DEATH", 
    "_SimulationMovementTracker__PENDING_SHOT_ID", 
    "_SimulationMovementTracker__cleanupSnapshots", 
    "_SimulationMovementTracker__getGunAngles", 
    "_SimulationMovementTracker__makeSnapshotID", 
    "_SimulationMovementTracker__onArenaPeriodChange", 
    "_SimulationMovementTracker__onTracerReceived", 
    "_SimulationMovementTracker__tick", 
    "clearSnapshot", 
    "create", 
    "destroy", 
    "getData", 
    "getSnapshot", 
    "saveSnapshot", 
    "setPendingShotID", 
    "start", 
    "stop"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__cleanupSnapshots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__getGunAngles

- Kind: method
- Signature: (veh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "veh"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__makeSnapshotID

- Kind: method
- Signature: (shotID, isKill)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shotID", 
      "isKill"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__onArenaPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "periodEndTime", 
      "periodLength", 
      "periodAdditionalInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__onTracerReceived

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationMovementTracker.clearSnapshot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shotID", 
      "isKill"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationMovementTracker.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationMovementTracker.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationMovementTracker.getData

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationMovementTracker.getSnapshot

- Kind: method
- Signature: (self, shotID, isKill)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shotID", 
      "isKill"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationMovementTracker.saveSnapshot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shotID", 
      "isKill"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "False"
    ], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationMovementTracker.setPendingShotID

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationMovementTracker.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.SimulationMovementTracker.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulation_movement_tracker.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.StateSwitcherComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CRITICAL_STATE", 
    "DAMAGED_STATE", 
    "NONE_STATE", 
    "NORMAL_STATE", 
    "getState", 
    "requestState"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### battleground.simulated_scene.StateSwitcherComponent.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getState(self: GenericComponents.StateSwitcherComponent) -> int


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.StateSwitcherComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getState(self: GenericComponents.StateSwitcherComponent) -> int\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.StateSwitcherComponent.requestState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestState(self: GenericComponents.StateSwitcherComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.StateSwitcherComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestState(self: GenericComponents.StateSwitcherComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### battleground.simulated_scene.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### battleground.simulated_scene.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.TankPartNames", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partName", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.TankPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.TimeDeltaMeter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "measureDeltaTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.simulated_scene.TimeDeltaMeter.measureDeltaTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.simulated_scene.TimeDeltaMeter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.VEHICLE_CLASS_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battleground.simulated_scene.VehicleSequenceParamsAttachedComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.simulated_scene._ANIMATION_DISTANCE_UPPER_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battleground.simulated_scene._ANIMATION_EASING_CURVE

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "t", 
      "c", 
      "d"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene._SimulationTimeScale

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "PAUSED", 
    "REAL_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.simulated_scene._calculateWorldHitPoint

- Kind: function
- Signature: (vehicle, segments)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "segments"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### battleground.simulated_scene._updateDynAttachments

- Kind: function
- Signature: (simulatedVehicle, dynAttachmentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "simulatedVehicle", 
      "dynAttachmentInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "number", 
      "precision", 
      "rounding"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "ROUND_HALF_UP"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battleground.simulated_scene.noexcept

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.postLowChargeShotInitialEvent

- Kind: function
- Signature: (visualState, spaceID, vehicleID, slotName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "visualState", 
      "spaceID", 
      "vehicleID", 
      "slotName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/public/mechanic_events.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.simulated_scene.viewitems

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

### battleground.simulated_scene.viewvalues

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

- battleground.simulated_scene.CallbackPauseManager — DECLARES_METHOD → battleground.simulated_scene.CallbackPauseManager._CallbackPauseManager__addDelayedCallback (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager — DECLARES_METHOD → battleground.simulated_scene.CallbackPauseManager._CallbackPauseManager__funcWrapper (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager — DECLARES_METHOD → battleground.simulated_scene.CallbackPauseManager.clearCallbacks (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager — DECLARES_METHOD → battleground.simulated_scene.CallbackPauseManager.delayCallback (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager — DECLARES_METHOD → battleground.simulated_scene.CallbackPauseManager.destroy (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager — DECLARES_METHOD → battleground.simulated_scene.CallbackPauseManager.hasDelayedCallback (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager — DECLARES_METHOD → battleground.simulated_scene.CallbackPauseManager.pauseCallbacks (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager — DECLARES_METHOD → battleground.simulated_scene.CallbackPauseManager.resumeCallbacks (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager — DECLARES_METHOD → battleground.simulated_scene.CallbackPauseManager.stopCallback (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__calcBombsDistribution (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__delayedAreaDestroy (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__showMarkerCallback (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__triggerOnCombatEquipmentShot (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager.createEquipmentSelectedArea (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager.handleKey (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager.onBecomeNonPlayer (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager.onBecomePlayer (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager.onCombatEquipmentShotLaunched (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager.onSmoke (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager.setEquipmentApplicationPoint (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager.setGUIVisible (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager.setVFXVisible (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager.showCarpetBombing (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager.showHittingArea (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager.testArtyStrike (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_METHOD → battleground.simulated_scene.CombatEquipmentManager.updatePlaneTrajectory (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager — DECLARES_PROPERTY → battleground.simulated_scene.CombatEquipmentManager.lastSmokeInfo (Runtime property descriptor)
- battleground.simulated_scene.CombatEquipmentManager — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.DamageFromShotDecoder — DECLARES_METHOD → battleground.simulated_scene.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder — DECLARES_METHOD → battleground.simulated_scene.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder — DECLARES_METHOD → battleground.simulated_scene.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder — DECLARES_METHOD → battleground.simulated_scene.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder — DECLARES_METHOD → battleground.simulated_scene.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder — DECLARES_METHOD → battleground.simulated_scene.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder — DECLARES_METHOD → battleground.simulated_scene.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder — DECLARES_METHOD → battleground.simulated_scene.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder — DECLARES_METHOD → battleground.simulated_scene.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder — DECLARES_METHOD → battleground.simulated_scene.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder — DECLARES_METHOD → battleground.simulated_scene.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.EffectsController — DECLARES_METHOD → battleground.simulated_scene.EffectsController._EffectsController__getLoadCallback (Runtime class dictionary)
- battleground.simulated_scene.EffectsController — DECLARES_METHOD → battleground.simulated_scene.EffectsController._EffectsController__removeEdgeDrawer (Runtime class dictionary)
- battleground.simulated_scene.EffectsController — DECLARES_METHOD → battleground.simulated_scene.EffectsController._EffectsController__removeGameObjects (Runtime class dictionary)
- battleground.simulated_scene.EffectsController — DECLARES_METHOD → battleground.simulated_scene.EffectsController._EffectsController__setTransformToGameObject (Runtime class dictionary)
- battleground.simulated_scene.EffectsController — DECLARES_METHOD → battleground.simulated_scene.EffectsController._EffectsController__spawnExplosionSphere (Runtime class dictionary)
- battleground.simulated_scene.EffectsController — DECLARES_METHOD → battleground.simulated_scene.EffectsController._EffectsController__spawnHitCone (Runtime class dictionary)
- battleground.simulated_scene.EffectsController — DECLARES_METHOD → battleground.simulated_scene.EffectsController._EffectsController__spawnImpactPoint (Runtime class dictionary)
- battleground.simulated_scene.EffectsController — DECLARES_METHOD → battleground.simulated_scene.EffectsController._EffectsController__spawnImpactZone (Runtime class dictionary)
- battleground.simulated_scene.EffectsController — DECLARES_METHOD → battleground.simulated_scene.EffectsController._EffectsController__spawnShellTrajectory (Runtime class dictionary)
- battleground.simulated_scene.EffectsController — DECLARES_METHOD → battleground.simulated_scene.EffectsController._EffectsController__spawnSpacedArmorImpactPoint (Runtime class dictionary)
- battleground.simulated_scene.EffectsController — DECLARES_METHOD → battleground.simulated_scene.EffectsController._EffectsController__spawnSpacedArmorLine (Runtime class dictionary)
- battleground.simulated_scene.EffectsController — DECLARES_METHOD → battleground.simulated_scene.EffectsController.destroy (Runtime class dictionary)
- battleground.simulated_scene.EffectsController — DECLARES_METHOD → battleground.simulated_scene.EffectsController.displayKillCamEffects (Runtime class dictionary)
- battleground.simulated_scene.EffectsController — DECLARES_METHOD → battleground.simulated_scene.EffectsController.hideEdges (Runtime class dictionary)
- battleground.simulated_scene.EffectsController — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.simulated_scene.GunInstallationSlot — DECLARES_METHOD → battleground.simulated_scene.GunInstallationSlot._GunInstallationSlot__collectObjectSlots (Runtime class dictionary)
- battleground.simulated_scene.GunInstallationSlot — DECLARES_METHOD → battleground.simulated_scene.GunInstallationSlot.getPartSlotNameByIndex (Runtime class dictionary)
- battleground.simulated_scene.GunInstallationSlot — DECLARES_METHOD → battleground.simulated_scene.GunInstallationSlot.getSlotPrefabs (Runtime class dictionary)
- battleground.simulated_scene.GunInstallationSlot — DECLARES_METHOD → battleground.simulated_scene.GunInstallationSlot.isMainInstallation (Runtime class dictionary)
- battleground.simulated_scene.GunInstallationSlot — DECLARES_METHOD → battleground.simulated_scene.GunInstallationSlot.isMainInstallationIndex (Runtime class dictionary)
- battleground.simulated_scene.GunInstallationSlot — DECLARES_PROPERTY → battleground.simulated_scene.GunInstallationSlot.objectSlots (Runtime property descriptor)
- battleground.simulated_scene.GunInstallationSlot — DECLARES_PROPERTY → battleground.simulated_scene.GunInstallationSlot.partSlotName (Runtime property descriptor)
- battleground.simulated_scene.GunInstallationSlot — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.IMapActivities — DECLARES_METHOD → battleground.simulated_scene.IMapActivities.generateOfflineActivities (Runtime class dictionary)
- battleground.simulated_scene.IMapActivities — DECLARES_METHOD → battleground.simulated_scene.IMapActivities.setPauseVisuals (Runtime class dictionary)
- battleground.simulated_scene.IMapActivities — DECLARES_METHOD → battleground.simulated_scene.IMapActivities.start (Runtime class dictionary)
- battleground.simulated_scene.IMapActivities — DECLARES_METHOD → battleground.simulated_scene.IMapActivities.stop (Runtime class dictionary)
- battleground.simulated_scene.IMapActivities — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.PostEffectSettings — DECLARES_METHOD → battleground.simulated_scene.PostEffectSettings._asdict (Runtime class dictionary)
- battleground.simulated_scene.PostEffectSettings — DECLARES_METHOD → battleground.simulated_scene.PostEffectSettings._make (Runtime class dictionary)
- battleground.simulated_scene.PostEffectSettings — DECLARES_METHOD → battleground.simulated_scene.PostEffectSettings._replace (Runtime class dictionary)
- battleground.simulated_scene.PostEffectSettings — DECLARES_PROPERTY → battleground.simulated_scene.PostEffectSettings.contrast (Runtime property descriptor)
- battleground.simulated_scene.PostEffectSettings — DECLARES_PROPERTY → battleground.simulated_scene.PostEffectSettings.saturation (Runtime property descriptor)
- battleground.simulated_scene.PostEffectSettings — DECLARES_PROPERTY → battleground.simulated_scene.PostEffectSettings.vignette (Runtime property descriptor)
- battleground.simulated_scene.PostEffectSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battleground.simulated_scene.SHELL_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.SequencePauseComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.SequenceSnapshotComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.Sequence — DECLARES_METHOD → battleground.simulated_scene.Sequence.addPauseReaction (Runtime class dictionary)
- battleground.simulated_scene.Sequence — DECLARES_METHOD → battleground.simulated_scene.Sequence.addStartReaction (Runtime class dictionary)
- battleground.simulated_scene.Sequence — DECLARES_METHOD → battleground.simulated_scene.Sequence.addStopReaction (Runtime class dictionary)
- battleground.simulated_scene.Sequence — DECLARES_METHOD → battleground.simulated_scene.Sequence.getDurationByLayerName (Runtime class dictionary)
- battleground.simulated_scene.Sequence — DECLARES_METHOD → battleground.simulated_scene.Sequence.pause (Runtime class dictionary)
- battleground.simulated_scene.Sequence — DECLARES_METHOD → battleground.simulated_scene.Sequence.removePauseReaction (Runtime class dictionary)
- battleground.simulated_scene.Sequence — DECLARES_METHOD → battleground.simulated_scene.Sequence.removeStartReaction (Runtime class dictionary)
- battleground.simulated_scene.Sequence — DECLARES_METHOD → battleground.simulated_scene.Sequence.removeStopReaction (Runtime class dictionary)
- battleground.simulated_scene.Sequence — DECLARES_METHOD → battleground.simulated_scene.Sequence.requestLayerChange (Runtime class dictionary)
- battleground.simulated_scene.Sequence — DECLARES_METHOD → battleground.simulated_scene.Sequence.requestLayerChangeByName (Runtime class dictionary)
- battleground.simulated_scene.Sequence — DECLARES_METHOD → battleground.simulated_scene.Sequence.requestTime (Runtime class dictionary)
- battleground.simulated_scene.Sequence — DECLARES_METHOD → battleground.simulated_scene.Sequence.start (Runtime class dictionary)
- battleground.simulated_scene.Sequence — DECLARES_METHOD → battleground.simulated_scene.Sequence.stop (Runtime class dictionary)
- battleground.simulated_scene.Sequence — DECLARES_METHOD → battleground.simulated_scene.Sequence.syncSubSequences (Runtime class dictionary)
- battleground.simulated_scene.Sequence — DECLARES_PROPERTY → battleground.simulated_scene.Sequence.activeLayerIdx (Runtime property descriptor)
- battleground.simulated_scene.Sequence — DECLARES_PROPERTY → battleground.simulated_scene.Sequence.activeLayerName (Runtime property descriptor)
- battleground.simulated_scene.Sequence — DECLARES_PROPERTY → battleground.simulated_scene.Sequence.duration (Runtime property descriptor)
- battleground.simulated_scene.Sequence — DECLARES_PROPERTY → battleground.simulated_scene.Sequence.layerNames (Runtime property descriptor)
- battleground.simulated_scene.Sequence — DECLARES_PROPERTY → battleground.simulated_scene.Sequence.speed (Runtime property descriptor)
- battleground.simulated_scene.Sequence — DECLARES_PROPERTY → battleground.simulated_scene.Sequence.state (Runtime property descriptor)
- battleground.simulated_scene.Sequence — DECLARES_PROPERTY → battleground.simulated_scene.Sequence.time (Runtime property descriptor)
- battleground.simulated_scene.Sequence — DECLARES_PROPERTY → battleground.simulated_scene.Sequence.transition (Runtime property descriptor)
- battleground.simulated_scene.Sequence — INHERITS → CGF.IComponent (Runtime class __bases__)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene._SimulatedScene__createSimulatedVehicle (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene._SimulatedScene__createSimulatedVehicles (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene._SimulatedScene__getMechanicsInfo (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene._SimulatedScene__getTurretAndGunLimits (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene._SimulatedScene__hideGameplayEntities (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene._SimulatedScene__isAttackerSPG (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene._SimulatedScene__isVehicleAnimationInProgress (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene._SimulatedScene__onAnimatorFinished (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene._SimulatedScene__onSimulatedSceneEnded (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene._SimulatedScene__pauseParticlesAndEffects (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene._SimulatedScene__pauseSequences (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene._SimulatedScene__prepareAnimations (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene._SimulatedScene__showGameplayEntities (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene._SimulatedScene__simulatedVehiclesAppearanceReady (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene._SimulatedScene__truncateMovementData (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene.create (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene.destroy (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene.disableScene (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene.displayEffects (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene.enableScene (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene.getMovementData (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene.hideEdgeEffects (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene.pauseOrResumeAnimations (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene.saveKillSnapshot (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene.setPendingShotID (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene.startAnimations (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene.updateParticlesTimeScale (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene.updateVehicleEntities (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_METHOD → battleground.simulated_scene.SimulatedScene.vehicleLoaded (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene — DECLARES_PROPERTY → battleground.simulated_scene.SimulatedScene.simulatedKillerID (Runtime property descriptor)
- battleground.simulated_scene.SimulatedScene — DECLARES_PROPERTY → battleground.simulated_scene.SimulatedScene.simulatedVictimID (Runtime property descriptor)
- battleground.simulated_scene.SimulatedScene — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.SimulatedVehicleType — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.SimulationAnimator — DECLARES_METHOD → battleground.simulated_scene.SimulationAnimator._SimulationAnimator__initSection (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator — DECLARES_METHOD → battleground.simulated_scene.SimulationAnimator._SimulationAnimator__onFinish (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator — DECLARES_METHOD → battleground.simulated_scene.SimulationAnimator._SimulationAnimator__setVehiclePosition (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator — DECLARES_METHOD → battleground.simulated_scene.SimulationAnimator._SimulationAnimator__startSection (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator — DECLARES_METHOD → battleground.simulated_scene.SimulationAnimator._SimulationAnimator__stopTick (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator — DECLARES_METHOD → battleground.simulated_scene.SimulationAnimator._SimulationAnimator__updateTrackAndWheelScroll (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator — DECLARES_METHOD → battleground.simulated_scene.SimulationAnimator.destroy (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator — DECLARES_METHOD → battleground.simulated_scene.SimulationAnimator.finish (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator — DECLARES_METHOD → battleground.simulated_scene.SimulationAnimator.isInProcess (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator — DECLARES_METHOD → battleground.simulated_scene.SimulationAnimator.pause (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator — DECLARES_METHOD → battleground.simulated_scene.SimulationAnimator.reset (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator — DECLARES_METHOD → battleground.simulated_scene.SimulationAnimator.setTimeScale (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator — DECLARES_METHOD → battleground.simulated_scene.SimulationAnimator.start (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator — DECLARES_METHOD → battleground.simulated_scene.SimulationAnimator.stop (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator — DECLARES_METHOD → battleground.simulated_scene.SimulationAnimator.tick (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator — INHERITS → helpers.CallbackDelayer.CallbackPauseManager (Runtime class __bases__)
- battleground.simulated_scene.SimulationAnimator — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- battleground.simulated_scene.SimulationMovementData — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementData._asdict (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementData — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementData._make (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementData — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementData._replace (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementData — DECLARES_PROPERTY → battleground.simulated_scene.SimulationMovementData.direction (Runtime property descriptor)
- battleground.simulated_scene.SimulationMovementData — DECLARES_PROPERTY → battleground.simulated_scene.SimulationMovementData.duration (Runtime property descriptor)
- battleground.simulated_scene.SimulationMovementData — DECLARES_PROPERTY → battleground.simulated_scene.SimulationMovementData.gunPitch (Runtime property descriptor)
- battleground.simulated_scene.SimulationMovementData — DECLARES_PROPERTY → battleground.simulated_scene.SimulationMovementData.position (Runtime property descriptor)
- battleground.simulated_scene.SimulationMovementData — DECLARES_PROPERTY → battleground.simulated_scene.SimulationMovementData.trackState (Runtime property descriptor)
- battleground.simulated_scene.SimulationMovementData — DECLARES_PROPERTY → battleground.simulated_scene.SimulationMovementData.turretYaw (Runtime property descriptor)
- battleground.simulated_scene.SimulationMovementData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battleground.simulated_scene.SimulationMovementTracker — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__cleanupSnapshots (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__getGunAngles (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__makeSnapshotID (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__onArenaPeriodChange (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__onTracerReceived (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__tick (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementTracker.clearSnapshot (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementTracker.create (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementTracker.destroy (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementTracker.getData (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementTracker.getSnapshot (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementTracker.saveSnapshot (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementTracker.setPendingShotID (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementTracker.start (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker — DECLARES_METHOD → battleground.simulated_scene.SimulationMovementTracker.stop (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.simulated_scene.StateSwitcherComponent — DECLARES_METHOD → battleground.simulated_scene.StateSwitcherComponent.getState (Runtime class dictionary)
- battleground.simulated_scene.StateSwitcherComponent — DECLARES_METHOD → battleground.simulated_scene.StateSwitcherComponent.requestState (Runtime class dictionary)
- battleground.simulated_scene.StateSwitcherComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- battleground.simulated_scene.TankPartNames — DECLARES_METHOD → battleground.simulated_scene.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- battleground.simulated_scene.TankPartNames — DECLARES_METHOD → battleground.simulated_scene.TankPartNames.getIdx (Runtime class dictionary)
- battleground.simulated_scene.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.TimeDeltaMeter — DECLARES_METHOD → battleground.simulated_scene.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- battleground.simulated_scene.TimeDeltaMeter — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.VEHICLE_CLASS_NAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battleground.simulated_scene.VehicleSequenceParamsAttachedComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene._SimulationTimeScale — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battleground.simulated_scene — IMPORTS → AreaDestructibles (Runtime module namespace reference)
- battleground.simulated_scene — IMPORTS → BigWorld (Runtime module namespace reference)
- battleground.simulated_scene — IMPORTS → CGF (Runtime module namespace reference)
- battleground.simulated_scene — IMPORTS → Event (Runtime module namespace reference)
- battleground.simulated_scene — IMPORTS → Math (Runtime module namespace reference)
- battleground.simulated_scene — IMPORTS → SimulatedVehicle (Runtime module namespace reference)
- battleground.simulated_scene — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battleground.simulated_scene — IMPORTS → logging (Runtime module namespace reference)
- battleground.simulated_scene — IMPORTS → math (Runtime module namespace reference)
- battleground.simulated_scene — IMPORTS → math_utils (Runtime module namespace reference)
- battleground.simulated_scene — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:44Z | runtime_introspection | Read-only REPL inventory: 204 symbols and 201 relationships.
