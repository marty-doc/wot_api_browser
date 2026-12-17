# VehicleCorrodingShotComponent runtime API

- Module: VehicleCorrodingShotComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:28Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### VehicleCorrodingShotComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "VEHICLE_VIEW_STATE", 
    "VehicleAbilityBaseComponent", 
    "VehicleCorrodingShotComponent", 
    "absolute_import"
  ]
}

### VehicleCorrodingShotComponent.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_VehicleAbilityBaseComponent__entityIDMatches", 
    "_VehicleAbilityBaseComponent__onCameraChanged", 
    "_VehicleAbilityBaseComponent__onSwitchingViewPoint", 
    "_VehicleAbilityBaseComponent__postponeCallProcessing", 
    "_VehicleAbilityBaseComponent__pushToPostponeCall", 
    "_canUpdateTimer", 
    "_destroy", 
    "_getDuration", 
    "_getEquipment", 
    "_getMarkerData", 
    "_getTimerData", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onUpdateObservedVehicleData", 
    "_subscribeOnEvents", 
    "_unSubscribeFromAllEvents", 
    "_updateMarker", 
    "_updateTimer", 
    "_updateVisuals", 
    "getInfo", 
    "onDestroy", 
    "onLeaveWorld", 
    "set_finishTime"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraName", 
      "currentVehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall

- Kind: method
- Signature: (self, func, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "func", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._canUpdateTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._getEquipment

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._getMarkerData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isShow"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._getTimerData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isShow"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData

- Kind: method
- Signature: (self, vehicleID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._subscribeOnEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._updateMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "isHide"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._updateTimer

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._updateVisuals

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isShow"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent.getInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleAbilityBaseComponent.set_finishTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleCorrodingShotComponent.VehicleAbilityBaseComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_royale/scripts/client/VehicleAbilityBaseComponent.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleCorrodingShotComponent.VehicleCorrodingShotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_VehicleCorrodingShotComponent__TIMER_VIEW_ID"
  ], 
  "bases": [
    "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleCorrodingShotComponent.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._canUpdateTimer (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._destroy (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._getDuration (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._getEquipment (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._getMarkerData (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._getTimerData (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._onAppearanceReady (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._onAvatarReady (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._subscribeOnEvents (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._updateMarker (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._updateTimer (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent._updateVisuals (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent.getInfo (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent.onDestroy (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent.onLeaveWorld (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleCorrodingShotComponent.VehicleAbilityBaseComponent.set_finishTime (Runtime class dictionary)
- VehicleCorrodingShotComponent.VehicleAbilityBaseComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleCorrodingShotComponent.VehicleCorrodingShotComponent — INHERITS → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:28Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 26 relationships.
