# AvatarInputHandler.player_notifications.siege_mode.camera_shaker runtime API

- Module: AvatarInputHandler.player_notifications.siege_mode.camera_shaker
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:15Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BigWorld", 
    "Math", 
    "SiegeModeCameraShaker", 
    "TankNodeNames", 
    "VEHICLE_SIEGE_STATE", 
    "absolute_import"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker.SiegeModeCameraShaker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SIEGE_CAMERA_IMPULSE", 
    "shake"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker.SiegeModeCameraShaker.shake

- Kind: method
- Signature: (_, newState, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.camera_shaker.SiegeModeCameraShaker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "_", 
      "newState", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/camera_shaker.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker.TankNodeNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4196, 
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

- AvatarInputHandler.player_notifications.siege_mode.camera_shaker.SiegeModeCameraShaker — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.camera_shaker.SiegeModeCameraShaker.shake (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.camera_shaker.SiegeModeCameraShaker — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.camera_shaker.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.camera_shaker — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.player_notifications.siege_mode.camera_shaker — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:15Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 8 relationships.
