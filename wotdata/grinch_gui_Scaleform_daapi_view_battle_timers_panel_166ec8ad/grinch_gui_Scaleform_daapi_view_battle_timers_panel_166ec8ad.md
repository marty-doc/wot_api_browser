# grinch.gui.Scaleform.daapi.view.battle.timers_panel runtime API

- Module: grinch.gui.Scaleform.daapi.view.battle.timers_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:42Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.battle.timers_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BATTLE_NOTIFICATIONS_TIMER_COLORS", 
    "BATTLE_NOTIFICATIONS_TIMER_LINKAGES", 
    "GrinchTimersPanel", 
    "R", 
    "TIMER_VIEW_STATE", 
    "TimersPanel", 
    "VEHICLE_VIEW_STATE", 
    "_CHASED_BY_MISSILE", 
    "_DART_STUN_UI_TIMER", 
    "_FLARE_MARK_UI_TIMER", 
    "_FREEZING_ZONE_UI_TIMER", 
    "_HEALING_INTERRUPTED", 
    "_TIMERS_PRIORITY", 
    "_TIMER_STATES", 
    "absolute_import", 
    "backport", 
    "grinch_battle_constants"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.BATTLE_NOTIFICATIONS_TIMER_COLORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CUSTOM", 
    "GRAY", 
    "GREEN", 
    "GREEN_DISABLED", 
    "LIGHT_BLUE", 
    "ORANGE", 
    "ORANGE_WARNING", 
    "RED", 
    "WHITE", 
    "YELLOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.BATTLE_NOTIFICATIONS_TIMER_LINKAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
  "attribute_names": [
    "AIRSTRIKE_ICON", 
    "BATTLE_ROYALE_COUNTER_TIMER_UI", 
    "BATTLE_ROYALE_DESTROY_TIMER_UI", 
    "BATTLE_ROYALE_TIMER_UI", 
    "BERSERKER_ICON", 
    "BLOCKED_ICON", 
    "COMP7_AGGRESSIVE_DETECTION_ICON", 
    "COMP7_ALLY_SUPPORT_ICON", 
    "COMP7_AOE_HEAL_ICON", 
    "COMP7_AOE_INSPIRE_ICON", 
    "COMP7_BERSERK_ICON", 
    "COMP7_CONCENTRATION_ICON", 
    "COMP7_HUNTER_ICON", 
    "COMP7_ILLUMINATION_FLARE_ICON", 
    "COMP7_JUGGERNAUT_ICON", 
    "COMP7_MARCH_ICON", 
    "COMP7_RISKY_ATTACK_HEAL_ICON", 
    "COMP7_RISKY_ATTACK_ICON", 
    "COMP7_SNIPER_ICON", 
    "COMP7_SURE_SHOT_ICON", 
    "CORRODING_SHOT_ICON", 
    "DAMAGING_DEATHZONE_ICON", 
    "DAMAGING_DEATHZONE_ICON_CN", 
    "DAMAGING_SMOKE_ICON", 
    "DANGER_ICON", 
    "DEATHZONE_ICON", 
    "DEATHZONE_ICON_CN", 
    "DESTROY_TIMER_DANGER_ZONE", 
    "DESTROY_TIMER_DANGER_ZONE_SMALL", 
    "DESTROY_TIMER_UI", 
    "DROWN_ICON", 
    "ENEMY_SMOKE_ICON", 
    "EVENTWARNING_ICON", 
    "FIRE_CIRCLE_ICON", 
    "FIRE_ICON", 
    "GAS_DRAFT_ICON", 
    "GRINCH_DANGER_ICON", 
    "GRINCH_DART_STUN_MARK_ICON", 
    "GRINCH_FLARE_MARK_ICON", 
    "GRINCH_INTERRUPTED_HEALING_ICON", 
    "GRINCH_MISSILE_ICON", 
    "GRINCH_WARNING_ICON", 
    "HALF_OVERTURNED_ICON", 
    "HEAL_ICON_FRONTLINE", 
    "HEAL_POINT_ICON", 
    "HP_RESTORE_ON_DAMAGE_ICON", 
    "INSPIRE_ICON", 
    "INSPIRE_SOURCE_ICON", 
    "ORANGE_ZONE_ICON_CONTENT", 
    "OVERTURNED_GREEN_ICON", 
    "OVERTURNED_ICON", 
    "POI_GREEN_ARTILLERY_ICON", 
    "POI_GREEN_ARTILLERY_SMALL_ICON", 
    "POI_GREEN_ILLUMINATION_FLARE_ICON", 
    "POI_GREEN_ILLUMINATION_FLARE_SMALL_ICON", 
    "POI_GREEN_RECON_ICON", 
    "POI_GREEN_RECON_SMALL_ICON", 
    "POI_MAIN_TIMER_UI", 
    "POI_ORANGE_ARTILLERY_ICON", 
    "POI_ORANGE_ARTILLERY_SMALL_ICON", 
    "POI_ORANGE_CROSS_ICON", 
    "POI_ORANGE_CROSS_SMALL_ICON", 
    "POI_ORANGE_ILLUMINATION_FLARE_ICON", 
    "POI_ORANGE_ILLUMINATION_FLARE_SMALL_ICON", 
    "POI_ORANGE_RECON_ICON", 
    "POI_ORANGE_RECON_SMALL_ICON", 
    "POI_SECONDARY_TIMER_UI", 
    "POI_TIMER_UI", 
    "RECOVERY_ICON", 
    "RECOVERY_ICON_CONTENT", 
    "RECOVERY_ZONE_ICON", 
    "RESUPPLY_TIMER_SMALL_UI", 
    "RESUPPLY_TIMER_UI", 
    "SECONDARY_TIMER_UI", 
    "SHIELD_ICON", 
    "SHOT_PASSION_ICON", 
    "SMOKE_ICON", 
    "STATUS_NOTIFICATION_TIMER", 
    "STEALTH_ICON", 
    "STEALTH_INACTIVE_ICON", 
    "STUN_ICON", 
    "TARGET_DESIGNATOR_ICON", 
    "THUNDER_STRIKE_ICON", 
    "UNDER_FIRE_ICON", 
    "WARNING_ICON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_generateMainTimersData", 
    "_onVehicleStateUpdated"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel._generateMainTimersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/timers_panel.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/timers_panel.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TIMER_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CRITICAL", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_TimersPanel__hasOverlappingMechanic", 
    "_TimersPanel__hideAll", 
    "_TimersPanel__initData", 
    "_TimersPanel__onCameraChanged", 
    "_TimersPanel__onCrosshairViewChanged", 
    "_TimersPanel__onVehicleControlling", 
    "_TimersPanel__playDeathZoneSound", 
    "_TimersPanel__playStunSoundIfNeed", 
    "_TimersPanel__setFireInVehicle", 
    "_TimersPanel__setVehicleInMapDeathZone", 
    "_TimersPanel__setVehicleInWaringZone", 
    "_TimersPanel__showCaptureBlockTimer", 
    "_TimersPanel__showStunTimer", 
    "_TimersPanel__showTargetDesignatorSpottedWarningTimer", 
    "_TimersPanel__stopSound", 
    "_TimersPanel__updateDangerZoneWarningNotification", 
    "_TimersPanel__updateHealingTimer", 
    "_TimersPanel__updatePanelPosition", 
    "_TimersPanel__updateRepairingTimer", 
    "_TimersPanel__updateSmokeTimer", 
    "_dispose", 
    "_generateMainTimersData", 
    "_generateSecondaryTimersData", 
    "_getInspireSecondaryTimerText", 
    "_getNotificationTimerData", 
    "_getTimersCollectionCls", 
    "_hideTimer", 
    "_onVehicleStateUpdated", 
    "_populate", 
    "_showDeathZoneTimer", 
    "_showDestroyTimer", 
    "_showTimer", 
    "_updateInspireTimer", 
    "lobbyContext", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__hasOverlappingMechanic

- Kind: method
- Signature: (self, vTypeDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vTypeDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__hideAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__initData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__onCameraChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctrlMode", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__onCrosshairViewChanged

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__onVehicleControlling

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__playDeathZoneSound

- Kind: method
- Signature: (self, code, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__playStunSoundIfNeed

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__setFireInVehicle

- Kind: method
- Signature: (self, isInFire)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInFire"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__setVehicleInMapDeathZone

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__setVehicleInWaringZone

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__showCaptureBlockTimer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__showStunTimer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__showTargetDesignatorSpottedWarningTimer

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__stopSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateDangerZoneWarningNotification

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateHealingTimer

- Kind: method
- Signature: (self, isSourceVehicle, isInactivation, endTime, duration, senderKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isSourceVehicle", 
      "isInactivation", 
      "endTime", 
      "duration", 
      "senderKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updatePanelPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateRepairingTimer

- Kind: method
- Signature: (self, isSourceVehicle, isInactivation, endTime, duration, senderKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isSourceVehicle", 
      "isInactivation", 
      "endTime", 
      "duration", 
      "senderKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateSmokeTimer

- Kind: method
- Signature: (self, smokeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "smokeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._generateMainTimersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._generateSecondaryTimersData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._getInspireSecondaryTimerText

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSourceVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._getNotificationTimerData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 13, 
    "argument_names": [
      "self", 
      "typeId", 
      "iconName", 
      "linkage", 
      "color", 
      "noiseVisible", 
      "pulseVisible", 
      "text", 
      "countdownVisible", 
      "isCanBeMainType", 
      "priority", 
      "iconOffsetY", 
      "description"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "orange", 
      "False", 
      "False", 
      "", 
      "True", 
      "False", 
      "10000", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._getTimersCollectionCls

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._hideTimer

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._showDeathZoneTimer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._showDestroyTimer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._showTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "typeID", 
      "totalTime", 
      "level", 
      "finishTime", 
      "startTime", 
      "isRestored"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._updateInspireTimer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "isSourceVehicle", 
      "isInactivation", 
      "endTime", 
      "duration", 
      "primary", 
      "equipmentID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/timers_panel.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel.VEHICLE_VIEW_STATE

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

### grinch.gui.Scaleform.daapi.view.battle.timers_panel._CHASED_BY_MISSILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel._DART_STUN_UI_TIMER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel._FLARE_MARK_UI_TIMER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel._FREEZING_ZONE_UI_TIMER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel._HEALING_INTERRUPTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.timers_panel._TIMER_STATES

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.timers_panel.BATTLE_NOTIFICATIONS_TIMER_COLORS — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.BATTLE_NOTIFICATIONS_TIMER_LINKAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel._generateMainTimersData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel._onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.GrinchTimersPanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.timers_panel.TimersPanel (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TIMER_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__hasOverlappingMechanic (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__hideAll (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__initData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__onCameraChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__onCrosshairViewChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__onVehicleControlling (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__playDeathZoneSound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__playStunSoundIfNeed (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__setFireInVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__setVehicleInMapDeathZone (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__setVehicleInWaringZone (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__showCaptureBlockTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__showStunTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__showTargetDesignatorSpottedWarningTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__stopSound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateDangerZoneWarningNotification (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateHealingTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updatePanelPosition (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateRepairingTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._TimersPanel__updateSmokeTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._generateMainTimersData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._generateSecondaryTimersData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._getInspireSecondaryTimerText (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._getNotificationTimerData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._getTimersCollectionCls (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._hideTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._showDeathZoneTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._showDestroyTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._showTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel._updateInspireTimer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — INHERITS → gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.TimersPanel — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel._TIMER_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel — IMPORTS → grinch.gui.battle_control.grinch_battle_constants (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.timers_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:42Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 45 relationships.
