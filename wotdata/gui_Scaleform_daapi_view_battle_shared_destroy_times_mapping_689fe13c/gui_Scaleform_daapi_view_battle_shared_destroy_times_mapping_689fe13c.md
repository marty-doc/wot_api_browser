# gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:19Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_NOTIFICATIONS_TIMER_TYPES", 
    "DEATH_ZONES", 
    "FrontendMapping", 
    "LOG_ERROR", 
    "SoundGroups", 
    "VEHICLE_MISC_STATUS", 
    "_TIMER_STATES", 
    "absolute_import", 
    "getDefaultDeathZonesCodes", 
    "getDefaultDeathZonesTexts", 
    "getDefaultMiscStatuses", 
    "getTimerViewTypeID", 
    "listvalues", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.BATTLE_NOTIFICATIONS_TIMER_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "BERSERKER", 
    "CAPTURE_BLOCK", 
    "COMP7_AGGRESSIVE_DETECTION", 
    "COMP7_ALLY_SUPPORT", 
    "COMP7_AOE_HEAL", 
    "COMP7_AOE_INSPIRE", 
    "COMP7_ARTYLLERY_SUPPORT", 
    "COMP7_BERSERK", 
    "COMP7_CONCENTRATION", 
    "COMP7_FAST_RECHARGE", 
    "COMP7_HUNTER", 
    "COMP7_ILLUMINATION_FLARE", 
    "COMP7_JUGGERNAUT", 
    "COMP7_MARCH", 
    "COMP7_POINT_RECON", 
    "COMP7_RISKY_ATTACK", 
    "COMP7_RISKY_ATTACK_HEAL", 
    "COMP7_SNIPER", 
    "COMP7_SURE_SHOT", 
    "CORRODING_SHOT", 
    "CRITICAL_VIEW", 
    "DAMAGING_SMOKE", 
    "DAMAGING_ZONE", 
    "DANGER_ZONE", 
    "DEATH_ZONE", 
    "DROWN", 
    "EVENT_WARNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "GAS_ATTACK", 
    "HALF_OVERTURNED", 
    "HEALING", 
    "HEALING_CD", 
    "HP_RESTORE_ON_DAMAGE", 
    "INSPIRE", 
    "INSPIRE_CD", 
    "INSPIRE_INACTIVATION_SOURCE", 
    "INSPIRE_SOURCE", 
    "LOOT_PICKUP", 
    "MAP_DEATH_ZONE", 
    "ORANGE_ZONE", 
    "OVERTURNED", 
    "POI_BLOCKED_NOT_INVADER", 
    "POI_BLOCKED_NOT_USED_ABILITY", 
    "POI_BLOCKED_OVERTURNED", 
    "POI_CAPTURING", 
    "POI_CAPTURING_INTERRUPTED", 
    "POI_COOLDOWN", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIRING_CD", 
    "RESUPPLY", 
    "SECTOR_AIRSTRIKE", 
    "SHOT_PASSION", 
    "SMOKE", 
    "STEALTH_RADAR", 
    "STEALTH_RADAR_INACTIVE", 
    "STUN", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "THUNDER_STRIKE", 
    "UNDER_FIRE", 
    "WARNING_VIEW", 
    "WARNING_ZONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.DEATH_ZONES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "SECTOR_AIRSTRIKE", 
    "SECTOR_AIRSUPPORT", 
    "SECTOR_BOMBING", 
    "STATIC"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_FrontendMapping__deathZonesCodes", 
    "_FrontendMapping__deathZonesSounds", 
    "_FrontendMapping__loadDeathZoneSounds", 
    "_FrontendMapping__miscStatuses", 
    "clear", 
    "getDeathZoneTimersTypesIDs", 
    "getDestroyTimersTypesIDs", 
    "getSoundByDeathZone", 
    "getTimerTypeIDByDeathZoneCode", 
    "getTimerTypeIDByMiscCode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping._FrontendMapping__loadDeathZoneSounds

- Kind: method
- Signature: (soundsIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping"
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping"
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getDeathZoneTimersTypesIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping"
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getDestroyTimersTypesIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping"
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getSoundByDeathZone

- Kind: method
- Signature: (self, code, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping"
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getTimerTypeIDByDeathZoneCode

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping"
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getTimerTypeIDByMiscCode

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping"
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.VEHICLE_MISC_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "DESTROYED_DEVICE_IS_REPAIRING", 
    "DUALGUN_CHARGER_STATE", 
    "IN_DEATH_ZONE", 
    "IS_OBSERVED_BY_ENEMY", 
    "OTHER_VEHICLE_DAMAGED_DEVICES_VISIBLE", 
    "SIEGE_MODE_STATE_CHANGED", 
    "VEHICLE_DROWN_WARNING", 
    "VEHICLE_IS_OVERTURNED", 
    "_NOT_USED"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping._TIMER_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "BERSERKER", 
    "CAPTURE_BLOCK", 
    "COMP7_AGGRESSIVE_DETECTION", 
    "COMP7_ALLY_SUPPORT", 
    "COMP7_AOE_HEAL", 
    "COMP7_AOE_INSPIRE", 
    "COMP7_ARTYLLERY_SUPPORT", 
    "COMP7_BERSERK", 
    "COMP7_CONCENTRATION", 
    "COMP7_FAST_RECHARGE", 
    "COMP7_HUNTER", 
    "COMP7_ILLUMINATION_FLARE", 
    "COMP7_JUGGERNAUT", 
    "COMP7_MARCH", 
    "COMP7_POINT_RECON", 
    "COMP7_RISKY_ATTACK", 
    "COMP7_RISKY_ATTACK_HEAL", 
    "COMP7_SNIPER", 
    "COMP7_SURE_SHOT", 
    "CORRODING_SHOT", 
    "CRITICAL_VIEW", 
    "DAMAGING_SMOKE", 
    "DAMAGING_ZONE", 
    "DANGER_ZONE", 
    "DEATH_ZONE", 
    "DROWN", 
    "EVENT_WARNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "GAS_ATTACK", 
    "HALF_OVERTURNED", 
    "HEALING", 
    "HEALING_CD", 
    "HP_RESTORE_ON_DAMAGE", 
    "INSPIRE", 
    "INSPIRE_CD", 
    "INSPIRE_INACTIVATION_SOURCE", 
    "INSPIRE_SOURCE", 
    "LOOT_PICKUP", 
    "MAP_DEATH_ZONE", 
    "ORANGE_ZONE", 
    "OVERTURNED", 
    "POI_BLOCKED_NOT_INVADER", 
    "POI_BLOCKED_NOT_USED_ABILITY", 
    "POI_BLOCKED_OVERTURNED", 
    "POI_CAPTURING", 
    "POI_CAPTURING_INTERRUPTED", 
    "POI_COOLDOWN", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIRING_CD", 
    "RESUPPLY", 
    "SECTOR_AIRSTRIKE", 
    "SHOT_PASSION", 
    "SMOKE", 
    "STEALTH_RADAR", 
    "STEALTH_RADAR_INACTIVE", 
    "STUN", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "THUNDER_STRIKE", 
    "UNDER_FIRE", 
    "WARNING_VIEW", 
    "WARNING_ZONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.getDefaultDeathZonesCodes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.getDefaultDeathZonesTexts

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.getDefaultMiscStatuses

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.getTimerViewTypeID

- Kind: function
- Signature: (level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.BATTLE_NOTIFICATIONS_TIMER_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping._FrontendMapping__loadDeathZoneSounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getDeathZoneTimersTypesIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getDestroyTimersTypesIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getSoundByDeathZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getTimerTypeIDByDeathZoneCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping.getTimerTypeIDByMiscCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping.FrontendMapping — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping._TIMER_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.destroy_times_mapping — IMPORTS → SoundGroups (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:19Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 11 relationships.
