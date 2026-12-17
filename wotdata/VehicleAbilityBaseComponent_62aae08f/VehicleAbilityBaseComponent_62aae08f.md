# VehicleAbilityBaseComponent runtime API

- Module: VehicleAbilityBaseComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:26Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### VehicleAbilityBaseComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BigWorld", 
    "EventsSubscriber", 
    "FEEDBACK_EVENT_ID", 
    "VehicleAbilityBaseComponent", 
    "absolute_import", 
    "vehicles"
  ]
}

### VehicleAbilityBaseComponent.EventsSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleAbilityBaseComponent.EventsSubscriber.addCallbackOnUnsubscribe

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.EventsSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleAbilityBaseComponent.EventsSubscriber.subscribeToContextEvent

- Kind: method
- Signature: (self, event, delegate, *contextIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.EventsSubscriber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "delegate"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### VehicleAbilityBaseComponent.EventsSubscriber.subscribeToEvent

- Kind: method
- Signature: (self, event, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.EventsSubscriber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "delegate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleAbilityBaseComponent.EventsSubscriber.unsubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.EventsSubscriber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VehicleAbilityBaseComponent.FEEDBACK_EVENT_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent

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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall

- Kind: method
- Signature: (self, func, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._canUpdateTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getEquipment

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getMarkerData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getTimerData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData

- Kind: method
- Signature: (self, vehicleID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._subscribeOnEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._updateMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._updateTimer

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._updateVisuals

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.getInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

### VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.set_finishTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleAbilityBaseComponent.EventsSubscriber — DECLARES_METHOD → VehicleAbilityBaseComponent.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- VehicleAbilityBaseComponent.EventsSubscriber — DECLARES_METHOD → VehicleAbilityBaseComponent.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- VehicleAbilityBaseComponent.EventsSubscriber — DECLARES_METHOD → VehicleAbilityBaseComponent.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- VehicleAbilityBaseComponent.EventsSubscriber — DECLARES_METHOD → VehicleAbilityBaseComponent.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- VehicleAbilityBaseComponent.EventsSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleAbilityBaseComponent.FEEDBACK_EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._canUpdateTimer (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._destroy (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getDuration (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getEquipment (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getMarkerData (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._getTimerData (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._onAppearanceReady (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._onAvatarReady (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._subscribeOnEvents (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._updateMarker (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._updateTimer (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent._updateVisuals (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.getInfo (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.onDestroy (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.onLeaveWorld (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent.set_finishTime (Runtime class dictionary)
- VehicleAbilityBaseComponent.VehicleAbilityBaseComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleAbilityBaseComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- VehicleAbilityBaseComponent — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:26Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 32 relationships.
