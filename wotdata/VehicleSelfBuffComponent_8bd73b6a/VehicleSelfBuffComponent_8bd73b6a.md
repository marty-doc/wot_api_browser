# VehicleSelfBuffComponent runtime API

- Module: VehicleSelfBuffComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:55Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### VehicleSelfBuffComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLE_MARKER_STATES", 
    "BattleRoyaleEquipments", 
    "BigWorld", 
    "VEHICLE_VIEW_STATE", 
    "VehicleAbilityBaseComponent", 
    "VehicleSelfBuffComponent", 
    "absolute_import"
  ]
}

### VehicleSelfBuffComponent.BATTLE_MARKER_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE_STATE", 
    "BERSERKER_STATE", 
    "COMP7_AGGRESSIVE_DETECTION_STATE", 
    "COMP7_ALLY_SUPPORT_STATE", 
    "COMP7_AOE_HEAL_STATE", 
    "COMP7_AOE_INSPIRE_STATE", 
    "COMP7_ARTYLLERY_SUPPORT_STATE", 
    "COMP7_BERSERK_STATE", 
    "COMP7_CONCENTRATION_STATE", 
    "COMP7_FAST_RECHARGE_STATE", 
    "COMP7_HUNTER_STATE", 
    "COMP7_ILLUMINATION_FLARE_MARKER", 
    "COMP7_JUGGERNAUT_STATE", 
    "COMP7_MARCH_STATE", 
    "COMP7_POINT_RECON_STATE", 
    "COMP7_RISKY_ATTACK_HEAL_STATE", 
    "COMP7_RISKY_ATTACK_STATE", 
    "COMP7_SNIPER_STATE", 
    "COMP7_SURE_SHOT_STATE", 
    "CONFIRMED_STATE", 
    "DEBUFF_STATE", 
    "ENGINEER_STATE", 
    "FIRE_CIRCLE_STATE", 
    "FL_REGENERATION_KIT_STATE", 
    "HEALING_STATE", 
    "INSPIRED_STATE", 
    "INSPIRING_STATE", 
    "REPAIRING_STATE", 
    "SHOT_PASSION_STATE", 
    "STEALTH_STATE", 
    "STUN_STATE", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "THUNDER_STRIKE_STATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleSelfBuffComponent.BattleRoyaleEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleSelfBuffComponent.VEHICLE_VIEW_STATE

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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent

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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall

- Kind: method
- Signature: (self, func, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._canUpdateTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getEquipment

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getMarkerData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getTimerData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData

- Kind: method
- Signature: (self, vehicleID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._subscribeOnEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._updateMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._updateTimer

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent._updateVisuals

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent.getInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleAbilityBaseComponent.set_finishTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleAbilityBaseComponent", 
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

### VehicleSelfBuffComponent.VehicleSelfBuffComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "EQUIPMENT_NAME", 
    "_VehicleSelfBuffComponent__MARKER_ID", 
    "_VehicleSelfBuffComponent__TIMER_VIEW_ID", 
    "_getDuration", 
    "_updateTimer"
  ], 
  "bases": [
    "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
  ]
}

### VehicleSelfBuffComponent.VehicleSelfBuffComponent._getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleSelfBuffComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleSelfBuffComponent.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleSelfBuffComponent.VehicleSelfBuffComponent._updateTimer

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleSelfBuffComponent.VehicleSelfBuffComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleSelfBuffComponent.py", 
    "first_line": 20, 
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

- VehicleSelfBuffComponent.BATTLE_MARKER_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleSelfBuffComponent.BattleRoyaleEquipments — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleSelfBuffComponent.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._canUpdateTimer (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._destroy (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getDuration (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getEquipment (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getMarkerData (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._getTimerData (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._onAppearanceReady (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._onAvatarReady (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._subscribeOnEvents (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._updateMarker (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._updateTimer (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent._updateVisuals (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent.getInfo (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent.onDestroy (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent.onLeaveWorld (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleAbilityBaseComponent.set_finishTime (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleAbilityBaseComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleSelfBuffComponent.VehicleSelfBuffComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleSelfBuffComponent._getDuration (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleSelfBuffComponent — DECLARES_METHOD → VehicleSelfBuffComponent.VehicleSelfBuffComponent._updateTimer (Runtime class dictionary)
- VehicleSelfBuffComponent.VehicleSelfBuffComponent — INHERITS → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent (Runtime class __bases__)
- VehicleSelfBuffComponent — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:55Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 31 relationships.
