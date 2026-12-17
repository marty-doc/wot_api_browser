# frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:44Z
- Symbols: 136
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ANIMATION_TYPES", 
    "BigWorld", 
    "CONSUMABLES_PANEL_SETTINGS", 
    "ConsumablesPanel", 
    "EQUIPMENT_TYPES", 
    "FLBattleReservesModifier", 
    "FrontlineBattleConsumablesPanel", 
    "FrontlineBattleConsumablesPanelMeta", 
    "R", 
    "TOOLTIPS_CONSTANTS", 
    "absolute_import", 
    "backport", 
    "getReserveIconPath", 
    "getVehicleClassFromVehicleType", 
    "makeCallbackWeak", 
    "partial", 
    "randomReservesEvents", 
    "searchRankForSlot", 
    "viewitems"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ANIMATION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CENTER_COUNTER", 
    "DARK_COLOR_TRANSFORM", 
    "FILL_PARTIALLY", 
    "GREEN_GLOW_HIDE", 
    "GREEN_GLOW_SHOW", 
    "MOVE_GREEN_BAR_DOWN", 
    "MOVE_GREEN_BAR_UP", 
    "MOVE_ORANGE_BAR_DOWN", 
    "MOVE_ORANGE_BAR_UP", 
    "NONE", 
    "SHOW_COUNTER_GREEN", 
    "SHOW_COUNTER_ORANGE", 
    "TIMER_INVISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.CONSUMABLES_PANEL_SETTINGS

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 100, 
  "attribute_names": [
    "_AMMO_END_IDX", 
    "_AMMO_START_IDX", 
    "_ConsumablesPanel__clearEquipmentGlow", 
    "_ConsumablesPanel__fillEquipments", 
    "_ConsumablesPanel__fillOptionalDevices", 
    "_ConsumablesPanel__fillShells", 
    "_ConsumablesPanel__genNextIdx", 
    "_ConsumablesPanel__getKeysGenerator", 
    "_ConsumablesPanel__handleAmmoPressed", 
    "_ConsumablesPanel__handleBWKey", 
    "_ConsumablesPanel__handleConsumableChoice", 
    "_ConsumablesPanel__onAmmoStatesUpdated", 
    "_ConsumablesPanel__onCrosshairViewChanged", 
    "_ConsumablesPanel__onDebuffStarted", 
    "_ConsumablesPanel__onOptionalDevicesCleared", 
    "_ConsumablesPanel__onSPGShotsIndicatorStateChanged", 
    "_ConsumablesPanel__onShellsCleared", 
    "_ConsumablesPanel__onVehicleFeedbackReceived", 
    "_ConsumablesPanel__resetStorages", 
    "_ConsumablesPanel__startReload", 
    "_ConsumablesPanel__startReloadDelayed", 
    "_ConsumablesPanel__updateMechanicShellMode", 
    "_EQUIPMENT_END_IDX", 
    "_EQUIPMENT_GLOW_TIME", 
    "_EQUIPMENT_START_IDX", 
    "_OPT_DEVICE_END_IDX", 
    "_OPT_DEVICE_START_IDX", 
    "_ORDERS_END_IDX", 
    "_ORDERS_START_IDX", 
    "_PANEL_MAX_LENGTH", 
    "_R_ARTEFACT_ICON", 
    "_addEquipmentSlot", 
    "_addListeners", 
    "_addOptionalDeviceSlot", 
    "_addShellSlot", 
    "_buildEquipmentSlotTooltipText", 
    "_canApplyingGlowEquipment", 
    "_clearAllEquipmentGlow", 
    "_dispose", 
    "_genKey", 
    "_generateEquipmentKey", 
    "_getAmmoIcon", 
    "_getEquipmentIcon", 
    "_getEquipmentIconPath", 
    "_getEquipmentIdxByKey", 
    "_getEquipmentKeyHandler", 
    "_getOptionalDeviceIcon", 
    "_getPanelSettings", 
    "_getToolTipEquipmentSlot", 
    "_handleEquipmentPressed", 
    "_handleEquipmentPressedResult", 
    "_hideEquipmentGlowCallback", 
    "_isAvatarEquipment", 
    "_isEquipmentSlot", 
    "_isIdxInKeysRange", 
    "_makeShellTooltip", 
    "_onCurrentShellChanged", 
    "_onEquipmentAdded", 
    "_onEquipmentCooldownInPercent", 
    "_onEquipmentCooldownTime", 
    "_onEquipmentReset", 
    "_onEquipmentUpdated", 
    "_onEquipmentsCleared", 
    "_onGunReloadTimeSet", 
    "_onGunSettingsSet", 
    "_onMappingChanged", 
    "_onNextShellChanged", 
    "_onOptionalDeviceAdded", 
    "_onOptionalDeviceUpdated", 
    "_onPostMortemSwitched", 
    "_onRespawnBaseMoving", 
    "_onShellsAdded", 
    "_onShellsUpdated", 
    "_onSlotBlocked", 
    "_onSlotWaited", 
    "_onVehicleStateUpdated", 
    "_populate", 
    "_removeListeners", 
    "_reset", 
    "_resetAmmo", 
    "_resetCds", 
    "_resetDelayedReload", 
    "_resetEquipmentSlot", 
    "_resetEquipments", 
    "_resetOptDevices", 
    "_setEquipmentKeyHandler", 
    "_showEquipmentGlow", 
    "_updateActivatedSlot", 
    "_updateEquipmentGlow", 
    "_updateEquipmentSlot", 
    "_updateEquipmentSlotTooltipText", 
    "_updateOptionalDeviceSlot", 
    "_updateShellSlot", 
    "handleAmmoKey", 
    "isActive", 
    "lobbyContext", 
    "onClickedToSlot", 
    "onPanelHidden", 
    "onPanelShown", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener", 
    "gui.Scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__clearEquipmentGlow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "equipmentIndex", 
      "cancelCallback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__fillEquipments

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 975, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__fillOptionalDevices

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 978, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__fillShells

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__genNextIdx

- Kind: method
- Signature: (self, full, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "full", 
      "start"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__getKeysGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__handleAmmoPressed

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__handleBWKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bwKey", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__handleConsumableChoice

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__onAmmoStatesUpdated

- Kind: method
- Signature: (self, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__onDebuffStarted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "debuffTime"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__onOptionalDevicesCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__onSPGShotsIndicatorStateChanged

- Kind: method
- Signature: (self, shotStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotStates"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 981, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__onShellsCleared

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, _, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "_", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__resetStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "storageRange", 
      "storageMask", 
      "clearKeys"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__startReload

- Kind: method
- Signature: (self, shellIndex, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shellIndex", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__startReloadDelayed

- Kind: method
- Signature: (self, shellIndex, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shellIndex", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__updateMechanicShellMode

- Kind: method
- Signature: (self, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStatesInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._addEquipmentSlot

- Kind: method
- Signature: (self, idx, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "intCD", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._addOptionalDeviceSlot

- Kind: method
- Signature: (self, idx, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "optDeviceInBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._addShellSlot

- Kind: method
- Signature: (self, idx, intCD, descriptor, quantity, gunSettings, isInfinite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "idx", 
      "intCD", 
      "descriptor", 
      "quantity", 
      "gunSettings", 
      "isInfinite"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._buildEquipmentSlotTooltipText

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._canApplyingGlowEquipment

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._clearAllEquipmentGlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._genKey

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._generateEquipmentKey

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getAmmoIcon

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "icon"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getEquipmentIcon

- Kind: method
- Signature: (self, idx, item, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "item", 
      "icon"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getEquipmentIconPath

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getEquipmentIdxByKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getEquipmentKeyHandler

- Kind: method
- Signature: (self, intCD, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getOptionalDeviceIcon

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "icon"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getPanelSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getToolTipEquipmentSlot

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._handleEquipmentPressed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._handleEquipmentPressedResult

- Kind: method
- Signature: (self, result, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "error"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 807, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._hideEquipmentGlowCallback

- Kind: method
- Signature: (self, equipmentIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipmentIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._isAvatarEquipment

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._isEquipmentSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._isIdxInKeysRange

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._makeShellTooltip

- Kind: method
- Signature: (self, descriptor, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "descriptor", 
      "gunSettings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onEquipmentAdded

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onEquipmentCooldownInPercent

- Kind: method
- Signature: (self, key, percent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "percent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onEquipmentCooldownTime

- Kind: method
- Signature: (self, key, timeLeft, isBaseTime, isFlash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "key", 
      "timeLeft", 
      "isBaseTime", 
      "isFlash"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onEquipmentReset

- Kind: method
- Signature: (self, oldIntCD, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "oldIntCD", 
      "intCD", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onEquipmentUpdated

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onEquipmentsCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onGunReloadTimeSet

- Kind: method
- Signature: (self, currShellCD, state, skipAutoLoader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currShellCD", 
      "state", 
      "skipAutoLoader"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onGunSettingsSet

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onMappingChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onNextShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onOptionalDeviceAdded

- Kind: method
- Signature: (self, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDeviceInBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onOptionalDeviceUpdated

- Kind: method
- Signature: (self, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDeviceInBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onShellsAdded

- Kind: method
- Signature: (self, intCD, descriptor, quantity, _, gunSettings, isInfinite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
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
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onShellsUpdated

- Kind: method
- Signature: (self, intCD, quantity, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "quantity"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onSlotBlocked

- Kind: method
- Signature: (self, slotId, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "quantity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onSlotWaited

- Kind: method
- Signature: (self, slotId, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "quantity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._resetAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._resetCds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._resetDelayedReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._resetEquipmentSlot

- Kind: method
- Signature: (self, idx, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "intCD", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._resetEquipments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._resetOptDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._setEquipmentKeyHandler

- Kind: method
- Signature: (self, item, bwKey, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "bwKey", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._showEquipmentGlow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "glowType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._updateActivatedSlot

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._updateEquipmentGlow

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._updateEquipmentSlot

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._updateEquipmentSlotTooltipText

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._updateOptionalDeviceSlot

- Kind: method
- Signature: (self, idx, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "optDeviceInBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._updateShellSlot

- Kind: method
- Signature: (self, idx, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "quantity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel.handleAmmoKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel.onClickedToSlot

- Kind: method
- Signature: (self, keyCode, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "keyCode", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel.onPanelHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel.onPanelShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/consumables_panel.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.EQUIPMENT_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FLBattleReservesModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FAST", 
    "RANDOM", 
    "STANDARD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_EMPTY_LOCKED_SLOT", 
    "_FrontlineBattleConsumablesPanel__EMPTY_SCALE_FORM_KEY", 
    "_FrontlineBattleConsumablesPanel__addEquipmentLevelToSlot", 
    "_FrontlineBattleConsumablesPanel__addEquipmentSlotS", 
    "_FrontlineBattleConsumablesPanel__addLockedInformationToEpicEquipment", 
    "_FrontlineBattleConsumablesPanel__possibleStacksDelayCB", 
    "_FrontlineBattleConsumablesPanel__stacksHideGrowDelayCB", 
    "_FrontlineBattleConsumablesPanel__updateEquipmentGlowCB", 
    "_FrontlineBattleConsumablesPanel__updateLockedInformation", 
    "_GLOW_DELAY", 
    "_R_EPIC_EQUIPMENT_ICON", 
    "_WAITED_SLOT_GLOW_TIME", 
    "_addEquipmentSlot", 
    "_addListeners", 
    "_getEquipmentIcon", 
    "_getEquipmentIdxByKey", 
    "_getEquipmentKeyHandler", 
    "_getPanelSettings", 
    "_getSlotIndex", 
    "_getToolTipEquipmentSlot", 
    "_handleEquipmentPressedStack", 
    "_onEquipmentAdded", 
    "_onEquipmentReset", 
    "_onSlotBlocked", 
    "_onSlotWaited", 
    "_removeListeners", 
    "_reset", 
    "_resetEquipmentSlot", 
    "_setEquipmentKeyHandler", 
    "_updateEquipmentSlot", 
    "_updateEquipmentSlotTooltipText", 
    "_updateLockedSlot", 
    "isRandomBattleReserves"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta", 
    "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._FrontlineBattleConsumablesPanel__addEquipmentLevelToSlot

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._FrontlineBattleConsumablesPanel__addEquipmentSlotS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 11, 
    "argument_names": [
      "self", 
      "index", 
      "bwKey", 
      "sfKey", 
      "quantity", 
      "timeRemaining", 
      "reloadingTime", 
      "iconPath", 
      "tooltipText", 
      "animation", 
      "isTooltipSpecial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._FrontlineBattleConsumablesPanel__addLockedInformationToEpicEquipment

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._FrontlineBattleConsumablesPanel__possibleStacksDelayCB

- Kind: method
- Signature: (self, idx, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "quantity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._FrontlineBattleConsumablesPanel__stacksHideGrowDelayCB

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._FrontlineBattleConsumablesPanel__updateEquipmentGlowCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._FrontlineBattleConsumablesPanel__updateLockedInformation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "idx", 
      "lockedID", 
      "tooltipStr", 
      "isSlotEmpty"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._addEquipmentSlot

- Kind: method
- Signature: (self, idx, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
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
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._getEquipmentIcon

- Kind: method
- Signature: (self, idx, item, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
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
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._getEquipmentIdxByKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._getEquipmentKeyHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._getPanelSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._getSlotIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._getToolTipEquipmentSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._handleEquipmentPressedStack

- Kind: method
- Signature: (self, intCD, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._onEquipmentAdded

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._onEquipmentReset

- Kind: method
- Signature: (self, oldIntCD, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "oldIntCD", 
      "intCD", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._onSlotBlocked

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._onSlotWaited

- Kind: method
- Signature: (self, slotId, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "quantity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._resetEquipmentSlot

- Kind: method
- Signature: (self, idx, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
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
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._setEquipmentKeyHandler

- Kind: method
- Signature: (self, item, bwKey, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "bwKey", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._updateEquipmentSlot

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._updateEquipmentSlotTooltipText

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._updateLockedSlot

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_consumables_panel.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel.isRandomBattleReserves

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_addEpicBattleEquipmentSlotS", 
    "as_showPossibleStacksS", 
    "as_updateLevelInformationS", 
    "as_updateLockedInformationS", 
    "as_updateStacksS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta.as_addEpicBattleEquipmentSlotS

- Kind: method
- Signature: (self, idx, keyCode, sfKeyCode, quantity, timeRemaining, reloadingTime, iconPath, isTooltipSpecial, tooltipText, animation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 11, 
    "argument_names": [
      "self", 
      "idx", 
      "keyCode", 
      "sfKeyCode", 
      "quantity", 
      "timeRemaining", 
      "reloadingTime", 
      "iconPath", 
      "isTooltipSpecial", 
      "tooltipText", 
      "animation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleConsumablesPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta.as_showPossibleStacksS

- Kind: method
- Signature: (self, idx, stack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "stack"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleConsumablesPanelMeta.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta.as_updateLevelInformationS

- Kind: method
- Signature: (self, idx, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleConsumablesPanelMeta.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta.as_updateLockedInformationS

- Kind: method
- Signature: (self, idx, lockedID, tooltipStr, isSlotEmpty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "idx", 
      "lockedID", 
      "tooltipStr", 
      "isSlotEmpty"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleConsumablesPanelMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta.as_updateStacksS

- Kind: method
- Signature: (self, idx, stack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "stack"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineBattleConsumablesPanelMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.getReserveIconPath

- Kind: function
- Signature: (icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_helpers.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.getVehicleClassFromVehicleType

- Kind: function
- Signature: (vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.partial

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.randomReservesEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onUpdate", 
      "type": "Event.Event"
    }, 
    {
      "name": "onSelectedReserve", 
      "type": "Event.Event"
    }, 
    {
      "name": "onChangedReservesModifier", 
      "type": "Event.Event"
    }, 
    {
      "name": "hidePanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShownPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShowPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "showPanel", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReservesEvents.ReservesEvents"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.searchRankForSlot

- Kind: function
- Signature: (slotIdx, slotEventsConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slotIdx", 
      "slotEventsConfig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/helpers/epic_game.py", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.viewitems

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

- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ANIMATION_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.CONSUMABLES_PANEL_SETTINGS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__clearEquipmentGlow (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__fillEquipments (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__fillOptionalDevices (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__fillShells (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__genNextIdx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__getKeysGenerator (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__handleAmmoPressed (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__handleBWKey (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__handleConsumableChoice (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__onAmmoStatesUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__onCrosshairViewChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__onDebuffStarted (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__onOptionalDevicesCleared (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__onSPGShotsIndicatorStateChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__onShellsCleared (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__onVehicleFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__resetStorages (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__startReload (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__startReloadDelayed (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._ConsumablesPanel__updateMechanicShellMode (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._addEquipmentSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._addListeners (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._addOptionalDeviceSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._addShellSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._buildEquipmentSlotTooltipText (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._canApplyingGlowEquipment (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._clearAllEquipmentGlow (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._genKey (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._generateEquipmentKey (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getAmmoIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getEquipmentIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getEquipmentIconPath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getEquipmentIdxByKey (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getEquipmentKeyHandler (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getOptionalDeviceIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getPanelSettings (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._getToolTipEquipmentSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._handleEquipmentPressed (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._handleEquipmentPressedResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._hideEquipmentGlowCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._isAvatarEquipment (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._isEquipmentSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._isIdxInKeysRange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._makeShellTooltip (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onCurrentShellChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onEquipmentAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onEquipmentCooldownInPercent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onEquipmentCooldownTime (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onEquipmentReset (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onEquipmentUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onEquipmentsCleared (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onGunReloadTimeSet (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onGunSettingsSet (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onMappingChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onNextShellChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onOptionalDeviceAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onOptionalDeviceUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onPostMortemSwitched (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onRespawnBaseMoving (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onShellsAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onShellsUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onSlotBlocked (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onSlotWaited (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._onVehicleStateUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._removeListeners (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._reset (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._resetAmmo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._resetCds (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._resetDelayedReload (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._resetEquipmentSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._resetEquipments (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._resetOptDevices (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._setEquipmentKeyHandler (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._showEquipmentGlow (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._updateActivatedSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._updateEquipmentGlow (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._updateEquipmentSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._updateEquipmentSlotTooltipText (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._updateOptionalDeviceSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel._updateShellSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel.handleAmmoKey (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel.onClickedToSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel.onPanelHidden (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel.onPanelShown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel.isActive (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — INHERITS → gui.Scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — INHERITS → gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.ConsumablesPanel — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FLBattleReservesModifier — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta.as_addEpicBattleEquipmentSlotS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta.as_showPossibleStacksS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta.as_updateLevelInformationS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta.as_updateLockedInformationS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta.as_updateStacksS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanelMeta — INHERITS → gui.Scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._FrontlineBattleConsumablesPanel__addEquipmentLevelToSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._FrontlineBattleConsumablesPanel__addEquipmentSlotS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._FrontlineBattleConsumablesPanel__addLockedInformationToEpicEquipment (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._FrontlineBattleConsumablesPanel__possibleStacksDelayCB (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._FrontlineBattleConsumablesPanel__stacksHideGrowDelayCB (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._FrontlineBattleConsumablesPanel__updateEquipmentGlowCB (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._FrontlineBattleConsumablesPanel__updateLockedInformation (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._addEquipmentSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._addListeners (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._getEquipmentIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._getEquipmentIdxByKey (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._getEquipmentKeyHandler (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._getPanelSettings (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._getSlotIndex (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._getToolTipEquipmentSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._handleEquipmentPressedStack (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._onEquipmentAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._onEquipmentReset (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._onSlotBlocked (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._onSlotWaited (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._removeListeners (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._reset (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._resetEquipmentSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._setEquipmentKeyHandler (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._updateEquipmentSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._updateEquipmentSlotTooltipText (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel._updateLockedSlot (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel.isRandomBattleReserves (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — INHERITS → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleConsumablesPanelMeta.FrontlineBattleConsumablesPanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.FrontlineBattleConsumablesPanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel — EXPOSES_RUNTIME_INSTANCE → ReservesEvents.ReservesEvents (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel — EXPOSES_RUNTIME_INSTANCE → items.EQUIPMENT_TYPES (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_consumables_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:44Z | runtime_introspection | Read-only REPL inventory: 136 symbols and 135 relationships.
