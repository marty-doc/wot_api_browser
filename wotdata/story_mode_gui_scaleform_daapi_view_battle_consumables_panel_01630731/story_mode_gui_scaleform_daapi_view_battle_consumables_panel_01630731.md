# story_mode.gui.scaleform.daapi.view.battle.consumables_panel runtime API

- Module: story_mode.gui.scaleform.daapi.view.battle.consumables_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:17Z
- Symbols: 112
- Resources: 0

## Runtime symbols

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CONSUMABLES_PANEL_SETTINGS", 
    "ConsumablesPanel", 
    "DistractionAbilityItem", 
    "MissionsDifficulty", 
    "ReconAbilityItem", 
    "SMConsumablesPanel", 
    "STAGES", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "missionsSchema"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.CONSUMABLES_PANEL_SETTINGS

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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel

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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__clearEquipmentGlow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillEquipments

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillOptionalDevices

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillShells

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__genNextIdx

- Kind: method
- Signature: (self, full, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__getKeysGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleAmmoPressed

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleBWKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleConsumableChoice

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onAmmoStatesUpdated

- Kind: method
- Signature: (self, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onDebuffStarted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onOptionalDevicesCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onSPGShotsIndicatorStateChanged

- Kind: method
- Signature: (self, shotStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onShellsCleared

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, _, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__resetStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__startReload

- Kind: method
- Signature: (self, shellIndex, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__startReloadDelayed

- Kind: method
- Signature: (self, shellIndex, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__updateMechanicShellMode

- Kind: method
- Signature: (self, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addEquipmentSlot

- Kind: method
- Signature: (self, idx, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addOptionalDeviceSlot

- Kind: method
- Signature: (self, idx, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addShellSlot

- Kind: method
- Signature: (self, idx, intCD, descriptor, quantity, gunSettings, isInfinite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._buildEquipmentSlotTooltipText

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._canApplyingGlowEquipment

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._clearAllEquipmentGlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._genKey

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._generateEquipmentKey

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getAmmoIcon

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentIcon

- Kind: method
- Signature: (self, idx, item, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentIconPath

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentIdxByKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentKeyHandler

- Kind: method
- Signature: (self, intCD, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getOptionalDeviceIcon

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getPanelSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getToolTipEquipmentSlot

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._handleEquipmentPressed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._handleEquipmentPressedResult

- Kind: method
- Signature: (self, result, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._hideEquipmentGlowCallback

- Kind: method
- Signature: (self, equipmentIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._isAvatarEquipment

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._isEquipmentSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._isIdxInKeysRange

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._makeShellTooltip

- Kind: method
- Signature: (self, descriptor, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentAdded

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentCooldownInPercent

- Kind: method
- Signature: (self, key, percent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentCooldownTime

- Kind: method
- Signature: (self, key, timeLeft, isBaseTime, isFlash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentReset

- Kind: method
- Signature: (self, oldIntCD, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentUpdated

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentsCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onGunReloadTimeSet

- Kind: method
- Signature: (self, currShellCD, state, skipAutoLoader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onGunSettingsSet

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onMappingChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onNextShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onOptionalDeviceAdded

- Kind: method
- Signature: (self, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onOptionalDeviceUpdated

- Kind: method
- Signature: (self, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onShellsAdded

- Kind: method
- Signature: (self, intCD, descriptor, quantity, _, gunSettings, isInfinite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onShellsUpdated

- Kind: method
- Signature: (self, intCD, quantity, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onSlotBlocked

- Kind: method
- Signature: (self, slotId, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onSlotWaited

- Kind: method
- Signature: (self, slotId, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetCds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetDelayedReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetEquipmentSlot

- Kind: method
- Signature: (self, idx, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetEquipments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetOptDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._setEquipmentKeyHandler

- Kind: method
- Signature: (self, item, bwKey, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._showEquipmentGlow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateActivatedSlot

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateEquipmentGlow

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateEquipmentSlot

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateEquipmentSlotTooltipText

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateOptionalDeviceSlot

- Kind: method
- Signature: (self, idx, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateShellSlot

- Kind: method
- Signature: (self, idx, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.handleAmmoKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.onClickedToSlot

- Kind: method
- Signature: (self, keyCode, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.onPanelHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.onPanelShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel", 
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

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.DistractionAbilityItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_PREFAB_URL", 
    "update"
  ], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.DistractionAbilityItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.DistractionAbilityItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.MissionsDifficulty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HARD", 
    "NORMAL", 
    "UNDEFINED", 
    "VERY_HARD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PREFAB_URL", 
    "_activateMapCase", 
    "_changeControlMode", 
    "_onSMReconEntityCreated", 
    "_turnOffMapCase", 
    "appLoader", 
    "becomeReady", 
    "canDeactivate", 
    "clear", 
    "getAnimationType", 
    "isInCooldown", 
    "isInPreparing", 
    "update", 
    "updateMapCase"
  ], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._activateMapCase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._changeControlMode

- Kind: method
- Signature: (mode, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mode"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._onSMReconEntityCreated

- Kind: method
- Signature: (self, entityId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._turnOffMapCase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.becomeReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem"
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.canDeactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.getAnimationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.isInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.isInPreparing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.updateMapCase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getActiveItemGlowType", 
    "_isNormalDifficultyMission", 
    "_updateEquipmentGlow"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel._getActiveItemGlowType

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel._isNormalDifficultyMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel._updateEquipmentGlow

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIVATING", 
    "DEACTIVATING", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.EQUIPMENT_STAGES", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.consumables_panel.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.CONSUMABLES_PANEL_SETTINGS — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__clearEquipmentGlow (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillEquipments (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillOptionalDevices (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__fillShells (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__genNextIdx (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__getKeysGenerator (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleAmmoPressed (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleBWKey (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__handleConsumableChoice (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onAmmoStatesUpdated (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onCrosshairViewChanged (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onDebuffStarted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onOptionalDevicesCleared (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onSPGShotsIndicatorStateChanged (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onShellsCleared (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__onVehicleFeedbackReceived (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__resetStorages (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__startReload (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__startReloadDelayed (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._ConsumablesPanel__updateMechanicShellMode (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addEquipmentSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addListeners (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addOptionalDeviceSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._addShellSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._buildEquipmentSlotTooltipText (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._canApplyingGlowEquipment (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._clearAllEquipmentGlow (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._dispose (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._genKey (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._generateEquipmentKey (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getAmmoIcon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentIcon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentIconPath (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentIdxByKey (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getEquipmentKeyHandler (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getOptionalDeviceIcon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getPanelSettings (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._getToolTipEquipmentSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._handleEquipmentPressed (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._handleEquipmentPressedResult (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._hideEquipmentGlowCallback (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._isAvatarEquipment (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._isEquipmentSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._isIdxInKeysRange (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._makeShellTooltip (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onCurrentShellChanged (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentAdded (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentCooldownInPercent (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentCooldownTime (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentReset (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentUpdated (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onEquipmentsCleared (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onGunReloadTimeSet (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onGunSettingsSet (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onMappingChanged (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onNextShellChanged (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onOptionalDeviceAdded (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onOptionalDeviceUpdated (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onPostMortemSwitched (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onRespawnBaseMoving (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onShellsAdded (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onShellsUpdated (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onSlotBlocked (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onSlotWaited (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._onVehicleStateUpdated (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._populate (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._removeListeners (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._reset (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetAmmo (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetCds (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetDelayedReload (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetEquipmentSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetEquipments (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._resetOptDevices (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._setEquipmentKeyHandler (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._showEquipmentGlow (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateActivatedSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateEquipmentGlow (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateEquipmentSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateEquipmentSlotTooltipText (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateOptionalDeviceSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel._updateShellSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.handleAmmoKey (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.onClickedToSlot (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.onPanelHidden (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.onPanelShown (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel.isActive (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — INHERITS → gui.Scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — INHERITS → gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ConsumablesPanel — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.DistractionAbilityItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.DistractionAbilityItem.update (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.DistractionAbilityItem — INHERITS → story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.MissionsDifficulty — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.MissionsDifficulty — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._activateMapCase (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._changeControlMode (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._onSMReconEntityCreated (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem._turnOffMapCase (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.canDeactivate (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.clear (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.getAnimationType (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.isInCooldown (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.isInPreparing (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.update (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.updateMapCase (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem.becomeReady (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.ReconAbilityItem — INHERITS → story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel._getActiveItemGlowType (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel._isNormalDifficultyMission (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel._updateEquipmentGlow (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.SMConsumablesPanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.STAGES — INHERITS → constants.EQUIPMENT_STAGES (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.consumables_panel.STAGES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:17Z | runtime_introspection | Read-only REPL inventory: 112 symbols and 114 relationships.
