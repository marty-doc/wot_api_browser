# last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:08Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "LSStatusNotificationTimerPanel", 
    "StatusNotificationTimerPanel", 
    "_COLORS", 
    "_LINKS", 
    "_LSHighPriorityGroup", 
    "_LSLINKS", 
    "_LSTYPES", 
    "_LS_SW_ITEMS", 
    "_TYPES", 
    "_logger", 
    "absolute_import", 
    "components", 
    "logging", 
    "sn_items"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.LSStatusNotificationTimerPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_generateItems", 
    "_generateNotificationTimerSettings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.LSStatusNotificationTimerPanel._generateItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.LSStatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/panel.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.LSStatusNotificationTimerPanel._generateNotificationTimerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.LSStatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/status_notifications/panel.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_DEFAULT_Y_SHIFT", 
    "_StatusNotificationTimerPanel__logDataCollection", 
    "_StatusNotificationTimerPanel__onCollectionUpdated", 
    "_StatusNotificationTimerPanel__onCrosshairViewChanged", 
    "_StatusNotificationTimerPanel__onReplayPaused", 
    "_StatusNotificationTimerPanel__onTimeWarpFinish", 
    "_StatusNotificationTimerPanel__setVerticalOffset", 
    "_VERTICAL_SHIFT_WITH_AUTOLOADER_IN_SNIPER_MODE", 
    "_addListeners", 
    "_addNotificationTimerSetting", 
    "_calcVerticalOffset", 
    "_dispose", 
    "_generateItems", 
    "_generateNotificationTimerSettings", 
    "_getComponentClass", 
    "_onVehicleControlling", 
    "_populate", 
    "_removeListeners", 
    "_sessionProvider", 
    "_updatePanelPosition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StatusNotificationsPanelMeta.StatusNotificationsPanelMeta", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__logDataCollection

- Kind: method
- Signature: (cls, vOs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vOs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCollectionUpdated

- Kind: method
- Signature: (self, vOs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vOs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCrosshairViewChanged

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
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

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onReplayPaused

- Kind: method
- Signature: (self, isPaused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPaused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onTimeWarpFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__setVerticalOffset

- Kind: method
- Signature: (self, verticalOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "verticalOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._addNotificationTimerSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 15, 
    "argument_names": [
      "self", 
      "data", 
      "typeId", 
      "iconName", 
      "linkage", 
      "color", 
      "noiseVisible", 
      "text", 
      "countdownVisible", 
      "iconOffsetY", 
      "iconSmallName", 
      "isReversedTimerDirection", 
      "canBlink", 
      "descriptionFontSize", 
      "descriptionOffsetY"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "orange", 
      "False", 
      "", 
      "True", 
      "0", 
      "", 
      "False", 
      "False", 
      "14", 
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._calcVerticalOffset

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._generateItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._generateNotificationTimerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._getComponentClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._onVehicleControlling

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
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

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._updatePanelPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel._COLORS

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

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel._LINKS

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

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel._LSHighPriorityGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.status_notifications.components.StatusNotificationsGroup"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel._LSLINKS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_DEATH_ZONE", 
    "LS_HALF_OVERTURN_SMALL", 
    "LS_PERSONAL_DEATH_ZONE", 
    "LS_PERSONAL_DEATH_ZONE_SMALL", 
    "LS_SHIELD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel._LSTYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_DEATH_ZONE", 
    "LS_PERSONAL_DEATH_ZONE", 
    "LS_SHIELD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel._TYPES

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

### last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.LSStatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.LSStatusNotificationTimerPanel._generateItems (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.LSStatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.LSStatusNotificationTimerPanel._generateNotificationTimerSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.LSStatusNotificationTimerPanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__logDataCollection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCollectionUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCrosshairViewChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onReplayPaused (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onTimeWarpFinish (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__setVerticalOffset (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._addListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._addNotificationTimerSetting (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._calcVerticalOffset (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._generateItems (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._generateNotificationTimerSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._getComponentClass (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._onVehicleControlling (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._removeListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel._updatePanelPosition (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — INHERITS → gui.Scaleform.daapi.view.meta.StatusNotificationsPanelMeta.StatusNotificationsPanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel.StatusNotificationTimerPanel — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel._COLORS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel._LINKS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel._LSHighPriorityGroup — INHERITS → gui.Scaleform.daapi.view.battle.shared.status_notifications.components.StatusNotificationsGroup (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel._LSLINKS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel._LSTYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel._TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel — IMPORTS → gui.Scaleform.daapi.view.battle.shared.status_notifications.components (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel — IMPORTS → gui.Scaleform.daapi.view.battle.shared.status_notifications.sn_items (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel — IMPORTS → last_stand.gui.scaleform.daapi.view.battle.status_notifications.sn_items (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.status_notifications.panel — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:08Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 33 relationships.
