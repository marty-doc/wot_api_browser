# VehicleThunderStrikeComponent runtime API

- Module: VehicleThunderStrikeComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:52Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### VehicleThunderStrikeComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_MARKER_STATES", 
    "BattleRoyaleEquipments", 
    "VEHICLE_VIEW_STATE", 
    "VehicleAbilityBaseComponent", 
    "VehicleThunderStrikeComponent", 
    "absolute_import"
  ]
}

### VehicleThunderStrikeComponent.BATTLE_MARKER_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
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

### VehicleThunderStrikeComponent.BattleRoyaleEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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

### VehicleThunderStrikeComponent.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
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

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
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

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall

- Kind: method
- Signature: (self, func, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._canUpdateTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._getEquipment

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._getMarkerData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._getTimerData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData

- Kind: method
- Signature: (self, vehicleID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._subscribeOnEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._updateMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._updateTimer

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._updateVisuals

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent.getInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleAbilityBaseComponent.set_finishTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleAbilityBaseComponent"
}

### VehicleThunderStrikeComponent.VehicleThunderStrikeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleThunderStrikeComponent__MARKER_ID", 
    "_VehicleThunderStrikeComponent__TIMER_VIEW_ID", 
    "_getDuration", 
    "_updateTimer"
  ], 
  "bases": [
    "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
  ]
}

### VehicleThunderStrikeComponent.VehicleThunderStrikeComponent._getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleThunderStrikeComponent"
}

### VehicleThunderStrikeComponent.VehicleThunderStrikeComponent._updateTimer

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleThunderStrikeComponent.VehicleThunderStrikeComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleThunderStrikeComponent.BATTLE_MARKER_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleThunderStrikeComponent.BattleRoyaleEquipments — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleThunderStrikeComponent.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._canUpdateTimer (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._destroy (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._getDuration (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._getEquipment (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._getMarkerData (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._getTimerData (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._onAppearanceReady (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._onAvatarReady (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._subscribeOnEvents (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._updateMarker (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._updateTimer (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent._updateVisuals (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent.getInfo (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent.onDestroy (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent.onLeaveWorld (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleAbilityBaseComponent.set_finishTime (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleAbilityBaseComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleThunderStrikeComponent.VehicleThunderStrikeComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleThunderStrikeComponent._getDuration (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleThunderStrikeComponent — DECLARES_METHOD → VehicleThunderStrikeComponent.VehicleThunderStrikeComponent._updateTimer (Runtime class dictionary)
- VehicleThunderStrikeComponent.VehicleThunderStrikeComponent — INHERITS → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:52Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 30 relationships.
