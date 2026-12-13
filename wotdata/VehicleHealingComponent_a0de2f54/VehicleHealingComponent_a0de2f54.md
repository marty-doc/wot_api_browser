# VehicleHealingComponent runtime API

- Module: VehicleHealingComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:32Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### VehicleHealingComponent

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
    "VehicleHealingComponent", 
    "absolute_import"
  ]
}

### VehicleHealingComponent.BATTLE_MARKER_STATES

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

### VehicleHealingComponent.BattleRoyaleEquipments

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

### VehicleHealingComponent.VEHICLE_VIEW_STATE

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

### VehicleHealingComponent.VehicleAbilityBaseComponent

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

### VehicleHealingComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall

- Kind: method
- Signature: (self, func, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._canUpdateTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._getEquipment

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._getMarkerData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._getTimerData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData

- Kind: method
- Signature: (self, vehicleID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._subscribeOnEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._updateMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._updateTimer

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent._updateVisuals

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent.getInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleAbilityBaseComponent.set_finishTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleAbilityBaseComponent"
}

### VehicleHealingComponent.VehicleHealingComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehicleHealingComponent__MARKER_ID", 
    "_VehicleHealingComponent__TIMER_VIEW_ID", 
    "_destroy", 
    "_getDuration", 
    "_getHealingArgs", 
    "_updateMarker", 
    "_updateTimer", 
    "set_isInactivation"
  ], 
  "bases": [
    "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
  ]
}

### VehicleHealingComponent.VehicleHealingComponent._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleHealingComponent"
}

### VehicleHealingComponent.VehicleHealingComponent._getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleHealingComponent"
}

### VehicleHealingComponent.VehicleHealingComponent._getHealingArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleHealingComponent"
}

### VehicleHealingComponent.VehicleHealingComponent._updateMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleHealingComponent"
}

### VehicleHealingComponent.VehicleHealingComponent._updateTimer

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleHealingComponent"
}

### VehicleHealingComponent.VehicleHealingComponent.set_isInactivation

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleHealingComponent.VehicleHealingComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleHealingComponent.BATTLE_MARKER_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleHealingComponent.BattleRoyaleEquipments — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleHealingComponent.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__entityIDMatches (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onCameraChanged (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__onSwitchingViewPoint (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__postponeCallProcessing (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._VehicleAbilityBaseComponent__pushToPostponeCall (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._canUpdateTimer (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._destroy (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._getDuration (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._getEquipment (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._getMarkerData (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._getTimerData (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._onAppearanceReady (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._onAvatarReady (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._onUpdateObservedVehicleData (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._subscribeOnEvents (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._unSubscribeFromAllEvents (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._updateMarker (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._updateTimer (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent._updateVisuals (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent.getInfo (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent.onDestroy (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent.onLeaveWorld (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleAbilityBaseComponent.set_finishTime (Runtime class dictionary)
- VehicleHealingComponent.VehicleAbilityBaseComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleHealingComponent.VehicleHealingComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleHealingComponent._destroy (Runtime class dictionary)
- VehicleHealingComponent.VehicleHealingComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleHealingComponent._getDuration (Runtime class dictionary)
- VehicleHealingComponent.VehicleHealingComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleHealingComponent._getHealingArgs (Runtime class dictionary)
- VehicleHealingComponent.VehicleHealingComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleHealingComponent._updateMarker (Runtime class dictionary)
- VehicleHealingComponent.VehicleHealingComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleHealingComponent._updateTimer (Runtime class dictionary)
- VehicleHealingComponent.VehicleHealingComponent — DECLARES_METHOD → VehicleHealingComponent.VehicleHealingComponent.set_isInactivation (Runtime class dictionary)
- VehicleHealingComponent.VehicleHealingComponent — INHERITS → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:32Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 34 relationships.
