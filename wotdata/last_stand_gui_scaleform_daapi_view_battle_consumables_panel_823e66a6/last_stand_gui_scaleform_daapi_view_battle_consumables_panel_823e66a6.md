# last_stand.gui.scaleform.daapi.view.battle.consumables_panel runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.consumables_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:39Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "AccountSettingsKeys", 
    "AmmoPanelSwitchPreset", 
    "BATTLE_CTRL_ID", 
    "BOOSTER_FACTOR_NAMES", 
    "BigWorld", 
    "CONSUMABLES_PANEL_SETTINGS", 
    "CallbackDelayer", 
    "ConsumablesPanelMeta", 
    "DEVICE_STATE_AS_DAMAGE", 
    "DEVICE_STATE_CRITICAL", 
    "DEVICE_STATE_DESTROYED", 
    "EMPTY_EQUIPMENT_TOOLTIP", 
    "EQUIPMENT_STAGES", 
    "IgnoreEntitySelection", 
    "LSConsumablesPanel", 
    "NeedEntitySelection", 
    "R", 
    "R_ICON_HUD", 
    "R_TEXT", 
    "TANKMEN_ROLES_ORDER_DICT", 
    "TOOLTIP_FORMAT", 
    "VEHICLE_DEVICE_IN_COMPLEX_ITEM", 
    "VEHICLE_VIEW_STATE", 
    "_ACTIVE_EQUIPMENT_STAGES", 
    "_PRESETS_CUSTOM_INDEXES", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "ceil", 
    "datetime", 
    "g_playerEvents", 
    "getSettings", 
    "getVehicleBoosterFactorsComponent", 
    "logging", 
    "lrange", 
    "partial", 
    "time", 
    "viewitems"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.AccountSettingsKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.AmmoPanelSwitchPreset

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "PRESET_1", 
    "PRESET_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.BOOSTER_FACTOR_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ABILITY_COST", 
    "ABILITY_DURATION", 
    "ABILITY_RADIUS", 
    "ALL", 
    "HEAL", 
    "OBELISK_TRANSLATED_DAMAGE", 
    "PICK_UP_RADIUS", 
    "PICK_UP_SOULS", 
    "RECEIVE_SOULS_AFTER_WAVE", 
    "RESTORE_SOULS_ON_RESPAWN", 
    "RETENTION_FACTORS", 
    "SOULS_CAPACITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CONSUMABLES_PANEL_SETTINGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE_ROYALE_SETTINGS_ID", 
    "DEFAULT_SETTINGS_ID", 
    "EPIC_BATTLE_SETTINGS_ID", 
    "GLOW_ID_GREEN", 
    "GLOW_ID_GREEN_ESPECIAL", 
    "GLOW_ID_GREEN_ESPECIAL_LARGE", 
    "GLOW_ID_GREEN_ESPECIAL_NO_ANIM", 
    "GLOW_ID_GREEN_SPECIAL", 
    "GLOW_ID_GREEN_UNLOCK", 
    "GLOW_ID_GREEN_UPGRADE", 
    "GLOW_ID_GREEN_USAGE", 
    "GLOW_ID_ORANGE", 
    "GLOW_ID_ORANGE_SPECIAL", 
    "GLOW_ID_ORANGE_UPGRADE", 
    "GLOW_ID_PURPLE_SITUATIONAL", 
    "MAPS_TRAINING_SETTINGS_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_addAbilitySlotS", 
    "as_addPassiveAbilitySlotS", 
    "as_resetPassiveAbilitiesS", 
    "as_setPreparedS", 
    "as_updateAbilityCostS", 
    "as_updateAbilityS", 
    "as_updatePassiveAbilityS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta.as_addAbilitySlotS

- Kind: method
- Signature: (self, idx, keyCode, sfKeyCode, quantity, timeRemaining, reloadingTime, iconPath, tooltipText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "idx", 
      "keyCode", 
      "sfKeyCode", 
      "quantity", 
      "timeRemaining", 
      "reloadingTime", 
      "iconPath", 
      "tooltipText"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta.as_addPassiveAbilitySlotS

- Kind: method
- Signature: (self, idx, iconPath, state, tooltipText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "idx", 
      "iconPath", 
      "state", 
      "tooltipText"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta.as_resetPassiveAbilitiesS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta.as_setPreparedS

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta.as_updateAbilityCostS

- Kind: method
- Signature: (self, idx, cost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "cost"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta.as_updateAbilityS

- Kind: method
- Signature: (self, idx, stage, count, timeRemaining, maxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "idx", 
      "stage", 
      "count", 
      "timeRemaining", 
      "maxTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta.as_updatePassiveAbilityS

- Kind: method
- Signature: (self, idx, iconPath, state, tooltipText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "idx", 
      "iconPath", 
      "state", 
      "tooltipText"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/ConsumablesPanelMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.DEVICE_STATE_CRITICAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.DEVICE_STATE_DESTROYED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.EQUIPMENT_STAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.IgnoreEntitySelection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "LS_BOOSTER_FACTORS", 
    "LS_EQUIPMENTS_NOT_IN_PANEL", 
    "LS_EQUIPMENT_UPDATE_INTERVAL", 
    "PERMANENT_GLOW_MIN_DURATION_SECONDS", 
    "_EQUIPMENT_END_IDX", 
    "_EQUIPMENT_START_IDX", 
    "_LS_EQUIPMENT_END_IDX", 
    "_LS_EQUIPMENT_START_IDX", 
    "_OPT_DEVICE_END_IDX", 
    "_OPT_DEVICE_START_IDX", 
    "_ORDERS_END_IDX", 
    "_ORDERS_START_IDX", 
    "_addLSEquipmentSlot", 
    "_bookNextSlotIdx", 
    "_buildEquipmentSlotTooltipText", 
    "_clearAllEquipmentGlow", 
    "_clearEquipmentGlow", 
    "_defferPermanentGlowChange", 
    "_dispose", 
    "_generateEquipmentKey", 
    "_getDurationSeconds", 
    "_getEquipmentIcon", 
    "_getUsageCost", 
    "_handleEquipmentPressed", 
    "_hasDuration", 
    "_hasUsageCost", 
    "_hidePermanentGlow", 
    "_initIndexes", 
    "_isAnyEquipmentModuleInState", 
    "_isGlowAllowed", 
    "_isGlowShown", 
    "_isLSEmptySlot", 
    "_isLSEquipment", 
    "_isLSPassive", 
    "_isLSSituational", 
    "_isPermamentGlowShown", 
    "_isSuperShell", 
    "_onArenaPeriodChange", 
    "_onCurrentShellChanged", 
    "_onEquipmentAdded", 
    "_onEquipmentUpdated", 
    "_onMappingChanged", 
    "_onOptionalDeviceAdded", 
    "_onShellsAdded", 
    "_onShellsUpdated", 
    "_onUpdateLSEquipmentTimer", 
    "_onVehicleStateUpdated", 
    "_populate", 
    "_replaceEquipmentKeyHandler", 
    "_reset", 
    "_resetCds", 
    "_showLSEquipmentGlow", 
    "_showPermanentGlow", 
    "_updateEquipmentGlow", 
    "_updateEquipmentSlot", 
    "_updateFactors", 
    "_updateLSEquipmentKeyHandlers", 
    "_updateShellGlow"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._addLSEquipmentSlot

- Kind: method
- Signature: (self, idx, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "intCD", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._bookNextSlotIdx

- Kind: method
- Signature: (self, startIdx, endIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startIdx", 
      "endIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._buildEquipmentSlotTooltipText

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._clearAllEquipmentGlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._clearEquipmentGlow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "equipmentIndex", 
      "cancelCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._defferPermanentGlowChange

- Kind: method
- Signature: (self, idx, glowMinDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "glowMinDuration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._generateEquipmentKey

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._getDurationSeconds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "variant", 
      "useCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._getEquipmentIcon

- Kind: method
- Signature: (self, idx, item, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "item", 
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._getUsageCost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "variant", 
      "useCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._handleEquipmentPressed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._hasDuration

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._hasUsageCost

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._hidePermanentGlow

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._initIndexes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isAnyEquipmentModuleInState

- Kind: method
- Signature: (self, equipment, checkDeviceStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "equipment", 
      "checkDeviceStates"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isGlowAllowed

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isGlowShown

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isLSEmptySlot

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isLSEquipment

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isLSPassive

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isLSSituational

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isPermamentGlowShown

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isSuperShell

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onArenaPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "periodEndTime", 
      "periodLength", 
      "periodAdditionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onEquipmentAdded

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onEquipmentUpdated

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onMappingChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onOptionalDeviceAdded

- Kind: method
- Signature: (self, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDeviceInBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onShellsAdded

- Kind: method
- Signature: (self, intCD, descriptor, quantity, _, gunSettings, isInfinite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "intCD", 
      "descriptor", 
      "quantity", 
      "_", 
      "gunSettings", 
      "isInfinite"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onShellsUpdated

- Kind: method
- Signature: (self, intCD, quantity, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "quantity"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onUpdateLSEquipmentTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._replaceEquipmentKeyHandler

- Kind: method
- Signature: (self, keysContainer, intCD, deviceName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "keysContainer", 
      "intCD", 
      "deviceName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._resetCds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._showLSEquipmentGlow

- Kind: method
- Signature: (self, idx, glowID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "glowID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._showPermanentGlow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "glowID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "2"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._updateEquipmentGlow

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._updateEquipmentSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "item", 
      "forceUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._updateFactors

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._updateLSEquipmentKeyHandlers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updateSlots"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._updateShellGlow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "quantity", 
      "prevQuantity"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.NeedEntitySelection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.TOOLTIP_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.VEHICLE_VIEW_STATE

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

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel._logger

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

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ceil

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ceil(x)\n\nReturn the ceiling of x as a float.\nThis is the smallest integral value >= x.", 
    "kind": "native_callable"
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.datetime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.


Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.getSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "ls26.2_keys_EU"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/ls_account_settings.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.getVehicleBoosterFactorsComponent

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/common/last_stand_common/ls_utils/boosters.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.consumables_panel.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.AccountSettingsKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.AmmoPanelSwitchPreset — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.BOOSTER_FACTOR_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CONSUMABLES_PANEL_SETTINGS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer.delayCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer.destroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer.stopCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta.as_addAbilitySlotS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta.as_addPassiveAbilitySlotS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta.as_resetPassiveAbilitiesS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta.as_setPreparedS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta.as_updateAbilityCostS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta.as_updateAbilityS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta.as_updatePassiveAbilityS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanelMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.EQUIPMENT_STAGES — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.IgnoreEntitySelection — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._addLSEquipmentSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._bookNextSlotIdx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._buildEquipmentSlotTooltipText (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._clearAllEquipmentGlow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._clearEquipmentGlow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._defferPermanentGlowChange (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._generateEquipmentKey (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._getDurationSeconds (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._getEquipmentIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._getUsageCost (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._handleEquipmentPressed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._hasDuration (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._hasUsageCost (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._hidePermanentGlow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._initIndexes (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isAnyEquipmentModuleInState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isGlowAllowed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isGlowShown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isLSEmptySlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isLSEquipment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isLSPassive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isLSSituational (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isPermamentGlowShown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._isSuperShell (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onArenaPeriodChange (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onCurrentShellChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onEquipmentAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onEquipmentUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onMappingChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onOptionalDeviceAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onShellsAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onShellsUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onUpdateLSEquipmentTimer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._replaceEquipmentKeyHandler (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._reset (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._resetCds (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._showLSEquipmentGlow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._showPermanentGlow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._updateEquipmentGlow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._updateEquipmentSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._updateFactors (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._updateLSEquipmentKeyHandlers (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel._updateShellGlow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.LSConsumablesPanel — INHERITS → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.NeedEntitySelection — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.datetime — INHERITS → datetime.date (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel — IMPORTS → logging (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.consumables_panel — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:39Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 81 relationships.
