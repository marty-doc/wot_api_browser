# frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:54Z
- Symbols: 119
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_NOTIFICATIONS_TIMER_TYPES", 
    "CaptureBlockSN", 
    "EPIC_CONSTS", 
    "FrontlineDeathZoneDamagingSN", 
    "FrontlineDeathZoneDangerSN", 
    "FrontlineDeathZoneWarningSN", 
    "FrontlineEnemySmokePostEffectSN", 
    "FrontlineEnemySmokeSN", 
    "FrontlineHealingCooldownSN", 
    "FrontlineHealingSN", 
    "FrontlineInspireCooldownSN", 
    "FrontlineInspireInactivationSourceSN", 
    "FrontlineInspireSN", 
    "FrontlineInspireSourceSN", 
    "FrontlineRepairingCooldownSN", 
    "FrontlineRepairingSN", 
    "FrontlineSmokeSN", 
    "IBattleSessionProvider", 
    "PROGRESS_CIRCLE_TYPE", 
    "R", 
    "RecoverySN", 
    "ResupplyTimerSN", 
    "SectorAirstrikeSN", 
    "StealthInactiveSN", 
    "StealthSN", 
    "VEHICLE_MISC_STATUS", 
    "VEHICLE_VIEW_STATE", 
    "_FrontlineLocalizationProvider", 
    "_FrontlineSmokeMixin", 
    "_StealthBaseSN", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "dependency", 
    "getEquipmentById", 
    "getSmokeDataByPredicate", 
    "sn_items", 
    "typing"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.BATTLE_NOTIFICATIONS_TIMER_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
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

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_CaptureBlockSN__onVehicleEntered", 
    "_CaptureBlockSN__onVehicleLeft", 
    "_getTitle", 
    "_update", 
    "destroy", 
    "getItemID", 
    "getViewTypeID", 
    "start"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN._CaptureBlockSN__onVehicleEntered

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN._CaptureBlockSN__onVehicleLeft

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN._getTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.EPIC_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "BASE_NEGATIVE_STATE", 
    "BASE_NEUTRAL_STATE", 
    "BASE_POSITIVE_STATE", 
    "BATTLE_LOST", 
    "BATTLE_WON", 
    "BAYONET_MESSAGE_ATK", 
    "BAYONET_MESSAGE_DEF", 
    "BOMBING_WARNING", 
    "DEFENDERS_REINFORCED_ATK", 
    "DEFENDERS_REINFORCED_DEF", 
    "HQ_BATTLE_START_ATK", 
    "HQ_BATTLE_START_DEF", 
    "HQ_DESTROYED_ATK", 
    "HQ_DESTROYED_DEF", 
    "LANE_1", 
    "LANE_2", 
    "LANE_3", 
    "MSG_HQ_ATTACK_ATK", 
    "MSG_HQ_ATTACK_DEF", 
    "MSG_OBJECTIVE_BASE_ATK", 
    "MSG_OBJECTIVE_BASE_DEF", 
    "MSG_OBJECTIVE_HQ_ATK", 
    "MSG_OBJECTIVE_HQ_DEF", 
    "MSG_OVERTIME", 
    "MSG_ZONE_CONTESTED_ATK", 
    "MSG_ZONE_CONTESTED_DEF", 
    "OTHERZONE_TRANSITION_ATK", 
    "OTHERZONE_TRANSITION_DEF", 
    "PLAYER_LANE_LIMIT_REACHED", 
    "PRIMARY_BASE_MISSION", 
    "PRIMARY_EMPTY_MISSION", 
    "PRIMARY_HQ_MISSION", 
    "PRIMARY_REGROUP_MISSION", 
    "PRIMARY_WAYPOINT_MISSION", 
    "PROTECTION_ZONE_WARNING", 
    "RANK_MESSAGE", 
    "RECOVERY_ACTIVE", 
    "RECOVERY_AVAILABLE", 
    "RECOVERY_BLOCKED", 
    "RECOVERY_CANCELED", 
    "RECOVERY_UNAVAILABLE", 
    "RESUPPLY_BLOCKED", 
    "RESUPPLY_FULL", 
    "RESUPPLY_READY", 
    "SECTOR_BOMBING", 
    "SECTOR_CAPTURED", 
    "SECTOR_CLOSED", 
    "SECTOR_CLOSING", 
    "SECTOR_FIGHTING", 
    "SELECTED_UI_MODE", 
    "SPECIFIC_TIME", 
    "SPECIFIC_TIME_POSITIVE", 
    "SPECTATOR_MODE_DEATHCAM", 
    "SPECTATOR_MODE_FOLLOW", 
    "SPECTATOR_MODE_FREECAM", 
    "SPECTATOR_VIEW_STATES", 
    "SPG_LIMIT_REACHED", 
    "TARGET_BASE", 
    "TARGET_HQ", 
    "TARGET_NONE", 
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER", 
    "TOP_RANK", 
    "UI_MODE_ATTACKER", 
    "UI_MODE_DEFENDER", 
    "ZONE_DEATH_TIMER_DELAY", 
    "ZONE_TRANSITION_ATK", 
    "ZONE_TRANSITION_DEF", 
    "ZONE_TRANSITION_MESSAGE_ATK", 
    "ZONE_TRANSITION_MESSAGE_DEF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineDeathZoneDamagingSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineDeathZoneDangerSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineDeathZoneWarningSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getSmokeData", 
    "_getTitle", 
    "_isSmokeFitsByTeam", 
    "_postEffectCondition"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN._getSmokeData

- Kind: method
- Signature: (self, smokesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "smokesInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN._getTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN._isSmokeFitsByTeam

- Kind: method
- Signature: (teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "teamID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN._postEffectCondition

- Kind: method
- Signature: (isPostEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isPostEffect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getSmokeData", 
    "_isSmokeFitsByTeam", 
    "_postEffectCondition"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN._getSmokeData

- Kind: method
- Signature: (self, smokesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "smokesInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN._isSmokeFitsByTeam

- Kind: method
- Signature: (teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "teamID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN._postEffectCondition

- Kind: method
- Signature: (isPostEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isPostEffect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineHealingCooldownSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineHealingSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireCooldownSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireInactivationSourceSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getIsPulseVisible"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireSN._getIsPulseVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireSourceSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getIsPulseVisible"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireSourceSN._getIsPulseVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireSourceSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineRepairingCooldownSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineRepairingSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getSmokeData", 
    "_isSmokeFitsByTeam", 
    "_postEffectCondition"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN._getSmokeData

- Kind: method
- Signature: (self, smokesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "smokesInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN._isSmokeFitsByTeam

- Kind: method
- Signature: (teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "teamID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN._postEffectCondition

- Kind: method
- Signature: (isPostEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isPostEffect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.PROGRESS_CIRCLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "RESUPPLY_CIRCLE", 
    "SECTOR_BASE_CIRCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getSupportedLevel", 
    "_getSupportedMiscStatus", 
    "_update", 
    "getItemID", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN._getSupportedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN._getSupportedMiscStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ResupplyTimerSN__onCircleStatusChanged", 
    "_ResupplyTimerSN__onProgressUpdate", 
    "_ResupplyTimerSN__onTimerUpdated", 
    "_ResupplyTimerSN__onVehicleEntered", 
    "_ResupplyTimerSN__onVehicleLeft", 
    "_ResupplyTimerSN__updateAdditionalState", 
    "_sessionProvider", 
    "_update", 
    "destroy", 
    "getItemID", 
    "getViewTypeID", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN._ResupplyTimerSN__onCircleStatusChanged

- Kind: method
- Signature: (self, circleType, pointIdx, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "circleType", 
      "pointIdx", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN._ResupplyTimerSN__onProgressUpdate

- Kind: method
- Signature: (self, circleType, _, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "circleType", 
      "_", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN._ResupplyTimerSN__onTimerUpdated

- Kind: method
- Signature: (self, circleType, pointIdx, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "circleType", 
      "pointIdx", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN._ResupplyTimerSN__onVehicleEntered

- Kind: method
- Signature: (self, circleType, pointIdx, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "circleType", 
      "pointIdx", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN._ResupplyTimerSN__onVehicleLeft

- Kind: method
- Signature: (self, circleType, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "circleType", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN._ResupplyTimerSN__updateAdditionalState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN._update

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.SectorAirstrikeSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getSupportedLevel", 
    "_getSupportedMiscStatus", 
    "getViewTypeID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.SectorAirstrikeSN._getSupportedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.SectorAirstrikeSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.SectorAirstrikeSN._getSupportedMiscStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.SectorAirstrikeSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.SectorAirstrikeSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.SectorAirstrikeSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthInactiveSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getInActivationState", 
    "_getTitle", 
    "getViewTypeID"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthInactiveSN._getInActivationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthInactiveSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthInactiveSN._getTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthInactiveSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthInactiveSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthInactiveSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getInActivationState", 
    "_getTitle", 
    "getViewTypeID"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthSN._getInActivationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthSN._getTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthSN.getViewTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.VEHICLE_MISC_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.VEHICLE_VIEW_STATE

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

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_stringResource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider._stringResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_isSmokeFitsByTeam", 
    "_postEffectCondition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin._isSmokeFitsByTeam

- Kind: method
- Signature: (teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "teamID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin._postEffectCondition

- Kind: method
- Signature: (isPostEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isPostEffect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_isValidForUpdateVisibility", 
    "_updateTimeValues", 
    "getItemID", 
    "start"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider", 
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN._isValidForUpdateVisibility

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN._updateTimeValues

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/sn_items.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.getEquipmentById

- Kind: function
- Signature: (equipmentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "equipmentId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/frontline_helpers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.getSmokeDataByPredicate

- Kind: function
- Signature: (smokeInfo, teamPredicate, postEffectPredicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "smokeInfo", 
      "teamPredicate", 
      "postEffectPredicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/frontline_helpers.py", 
    "first_line": 10, 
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

- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.BATTLE_NOTIFICATIONS_TIMER_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN._CaptureBlockSN__onVehicleEntered (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN._CaptureBlockSN__onVehicleLeft (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN._getTitle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN._update (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN.destroy (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN.getItemID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN.getViewTypeID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.CaptureBlockSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.EPIC_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineDeathZoneDamagingSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineDeathZoneDamagingSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDamagingSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineDeathZoneDangerSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineDeathZoneDangerSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneDangerSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineDeathZoneWarningSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineDeathZoneWarningSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DeathZoneWarningSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN._getSmokeData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN._getTitle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN._isSmokeFitsByTeam (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN._postEffectCondition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokePostEffectSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN._getSmokeData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN._isSmokeFitsByTeam (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN._postEffectCondition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineEnemySmokeSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.EnemySmokeSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineHealingCooldownSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineHealingCooldownSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingCooldownSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineHealingSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineHealingSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.HealingSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireCooldownSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireCooldownSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireCooldownSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireInactivationSourceSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireInactivationSourceSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireInactivationSourceSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireSN._getIsPulseVisible (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireSourceSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireSourceSN._getIsPulseVisible (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireSourceSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineInspireSourceSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.InspireSourceSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineRepairingCooldownSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineRepairingCooldownSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingCooldownSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineRepairingSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineRepairingSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.RepairingSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN._getSmokeData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN._isSmokeFitsByTeam (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN._postEffectCondition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.FrontlineSmokeSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.SmokeSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.PROGRESS_CIRCLE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN._getSupportedLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN._getSupportedMiscStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN._update (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN.getItemID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN.getViewTypeID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.RecoverySN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN._ResupplyTimerSN__onCircleStatusChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN._ResupplyTimerSN__onProgressUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN._ResupplyTimerSN__onTimerUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN._ResupplyTimerSN__onVehicleEntered (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN._ResupplyTimerSN__onVehicleLeft (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN._ResupplyTimerSN__updateAdditionalState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN._update (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN.destroy (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN.getItemID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN.getViewTypeID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.ResupplyTimerSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.TimerSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.SectorAirstrikeSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.SectorAirstrikeSN._getSupportedLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.SectorAirstrikeSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.SectorAirstrikeSN._getSupportedMiscStatus (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.SectorAirstrikeSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.SectorAirstrikeSN.getViewTypeID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.SectorAirstrikeSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.DestroyMiscTimerSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthInactiveSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthInactiveSN._getInActivationState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthInactiveSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthInactiveSN._getTitle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthInactiveSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthInactiveSN.getViewTypeID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthInactiveSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthSN._getInActivationState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthSN._getTitle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthSN.getViewTypeID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.StealthSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider._stringResource (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.LocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin._isSmokeFitsByTeam (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin._postEffectCondition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineSmokeMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN._isValidForUpdateVisibility (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN._updateTimeValues (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN.getItemID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN — INHERITS → frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._FrontlineLocalizationProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items._StealthBaseSN — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items.BuffSN (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items — IMPORTS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.status_notifications.sn_items — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:54Z | runtime_introspection | Read-only REPL inventory: 119 symbols and 139 relationships.
