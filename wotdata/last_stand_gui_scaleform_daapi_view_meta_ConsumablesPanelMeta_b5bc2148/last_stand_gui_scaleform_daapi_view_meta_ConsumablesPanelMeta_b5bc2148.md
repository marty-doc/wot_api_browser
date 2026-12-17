# last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta runtime API

- Module: last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:26Z
- Symbols: 97
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ConsumablesPanel", 
    "ConsumablesPanelMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel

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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__clearEquipmentGlow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__fillEquipments

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__fillOptionalDevices

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__fillShells

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__genNextIdx

- Kind: method
- Signature: (self, full, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__getKeysGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__handleAmmoPressed

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__handleBWKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__handleConsumableChoice

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onAmmoStatesUpdated

- Kind: method
- Signature: (self, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onDebuffStarted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onOptionalDevicesCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onSPGShotsIndicatorStateChanged

- Kind: method
- Signature: (self, shotStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onShellsCleared

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, _, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__resetStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__startReload

- Kind: method
- Signature: (self, shellIndex, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__startReloadDelayed

- Kind: method
- Signature: (self, shellIndex, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__updateMechanicShellMode

- Kind: method
- Signature: (self, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addEquipmentSlot

- Kind: method
- Signature: (self, idx, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addOptionalDeviceSlot

- Kind: method
- Signature: (self, idx, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addShellSlot

- Kind: method
- Signature: (self, idx, intCD, descriptor, quantity, gunSettings, isInfinite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._buildEquipmentSlotTooltipText

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._canApplyingGlowEquipment

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._clearAllEquipmentGlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._genKey

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._generateEquipmentKey

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getAmmoIcon

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentIcon

- Kind: method
- Signature: (self, idx, item, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentIconPath

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentIdxByKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentKeyHandler

- Kind: method
- Signature: (self, intCD, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getOptionalDeviceIcon

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getPanelSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getToolTipEquipmentSlot

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._handleEquipmentPressed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._handleEquipmentPressedResult

- Kind: method
- Signature: (self, result, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._hideEquipmentGlowCallback

- Kind: method
- Signature: (self, equipmentIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._isAvatarEquipment

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._isEquipmentSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._isIdxInKeysRange

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._makeShellTooltip

- Kind: method
- Signature: (self, descriptor, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentAdded

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentCooldownInPercent

- Kind: method
- Signature: (self, key, percent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentCooldownTime

- Kind: method
- Signature: (self, key, timeLeft, isBaseTime, isFlash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentReset

- Kind: method
- Signature: (self, oldIntCD, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentUpdated

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentsCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onGunReloadTimeSet

- Kind: method
- Signature: (self, currShellCD, state, skipAutoLoader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onGunSettingsSet

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onMappingChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onNextShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onOptionalDeviceAdded

- Kind: method
- Signature: (self, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onOptionalDeviceUpdated

- Kind: method
- Signature: (self, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onShellsAdded

- Kind: method
- Signature: (self, intCD, descriptor, quantity, _, gunSettings, isInfinite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onShellsUpdated

- Kind: method
- Signature: (self, intCD, quantity, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onSlotBlocked

- Kind: method
- Signature: (self, slotId, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onSlotWaited

- Kind: method
- Signature: (self, slotId, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetCds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetDelayedReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetEquipmentSlot

- Kind: method
- Signature: (self, idx, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetEquipments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetOptDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._setEquipmentKeyHandler

- Kind: method
- Signature: (self, item, bwKey, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._showEquipmentGlow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateActivatedSlot

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateEquipmentGlow

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateEquipmentSlot

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateEquipmentSlotTooltipText

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateOptionalDeviceSlot

- Kind: method
- Signature: (self, idx, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateShellSlot

- Kind: method
- Signature: (self, idx, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.handleAmmoKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.onClickedToSlot

- Kind: method
- Signature: (self, keyCode, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.onPanelHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.onPanelShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta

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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_addAbilitySlotS

- Kind: method
- Signature: (self, idx, keyCode, sfKeyCode, quantity, timeRemaining, reloadingTime, iconPath, tooltipText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_addPassiveAbilitySlotS

- Kind: method
- Signature: (self, idx, iconPath, state, tooltipText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_resetPassiveAbilitiesS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_setPreparedS

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_updateAbilityCostS

- Kind: method
- Signature: (self, idx, cost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_updateAbilityS

- Kind: method
- Signature: (self, idx, stage, count, timeRemaining, maxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta", 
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

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_updatePassiveAbilityS

- Kind: method
- Signature: (self, idx, iconPath, state, tooltipText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_addAbilitySlotS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_addPassiveAbilitySlotS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_resetPassiveAbilitiesS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_setPreparedS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_updateAbilityCostS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_updateAbilityS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_updatePassiveAbilityS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__clearEquipmentGlow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__fillEquipments (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__fillOptionalDevices (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__fillShells (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__genNextIdx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__getKeysGenerator (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__handleAmmoPressed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__handleBWKey (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__handleConsumableChoice (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onAmmoStatesUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onCrosshairViewChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onDebuffStarted (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onOptionalDevicesCleared (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onSPGShotsIndicatorStateChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onShellsCleared (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onVehicleFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__resetStorages (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__startReload (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__startReloadDelayed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__updateMechanicShellMode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addEquipmentSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addOptionalDeviceSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addShellSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._buildEquipmentSlotTooltipText (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._canApplyingGlowEquipment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._clearAllEquipmentGlow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._genKey (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._generateEquipmentKey (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getAmmoIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentIconPath (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentIdxByKey (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentKeyHandler (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getOptionalDeviceIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getPanelSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getToolTipEquipmentSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._handleEquipmentPressed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._handleEquipmentPressedResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._hideEquipmentGlowCallback (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._isAvatarEquipment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._isEquipmentSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._isIdxInKeysRange (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._makeShellTooltip (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onCurrentShellChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentCooldownInPercent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentCooldownTime (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentReset (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentsCleared (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onGunReloadTimeSet (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onGunSettingsSet (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onMappingChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onNextShellChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onOptionalDeviceAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onOptionalDeviceUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onRespawnBaseMoving (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onShellsAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onShellsUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onSlotBlocked (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onSlotWaited (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._removeListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._reset (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetAmmo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetCds (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetDelayedReload (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetEquipmentSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetEquipments (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetOptDevices (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._setEquipmentKeyHandler (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._showEquipmentGlow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateActivatedSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateEquipmentGlow (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateEquipmentSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateEquipmentSlotTooltipText (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateOptionalDeviceSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateShellSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.handleAmmoKey (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.onClickedToSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.onPanelHidden (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.onPanelShown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.isActive (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — INHERITS → gui.Scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — INHERITS → gui.battle_control.controllers.consumables.ammo_ctrl.IAmmoListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:26Z | runtime_introspection | Read-only REPL inventory: 97 symbols and 98 relationships.
