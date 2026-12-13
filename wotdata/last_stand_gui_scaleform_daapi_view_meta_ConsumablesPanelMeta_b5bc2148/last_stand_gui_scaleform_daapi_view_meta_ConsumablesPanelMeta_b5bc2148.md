# last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta runtime API

- Module: last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:35Z
- Symbols: 97
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 103, 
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
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__fillEquipments

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__fillOptionalDevices

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__fillShells

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__genNextIdx

- Kind: method
- Signature: (self, full, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__getKeysGenerator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__handleAmmoPressed

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__handleBWKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__handleConsumableChoice

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onAmmoStatesUpdated

- Kind: method
- Signature: (self, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onDebuffStarted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onOptionalDevicesCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onSPGShotsIndicatorStateChanged

- Kind: method
- Signature: (self, shotStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onShellsCleared

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, _, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__resetStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__startReload

- Kind: method
- Signature: (self, shellIndex, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__startReloadDelayed

- Kind: method
- Signature: (self, shellIndex, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._ConsumablesPanel__updateMechanicShellMode

- Kind: method
- Signature: (self, ammoStatesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addEquipmentSlot

- Kind: method
- Signature: (self, idx, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addOptionalDeviceSlot

- Kind: method
- Signature: (self, idx, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._addShellSlot

- Kind: method
- Signature: (self, idx, intCD, descriptor, quantity, gunSettings, isInfinite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._buildEquipmentSlotTooltipText

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._canApplyingGlowEquipment

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._clearAllEquipmentGlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._genKey

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._generateEquipmentKey

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getAmmoIcon

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentIcon

- Kind: method
- Signature: (self, idx, item, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentIconPath

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentIdxByKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getEquipmentKeyHandler

- Kind: method
- Signature: (self, intCD, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getOptionalDeviceIcon

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getPanelSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._getToolTipEquipmentSlot

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._handleEquipmentPressed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._handleEquipmentPressedResult

- Kind: method
- Signature: (self, result, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._hideEquipmentGlowCallback

- Kind: method
- Signature: (self, equipmentIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._isAvatarEquipment

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._isEquipmentSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._isIdxInKeysRange

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._makeShellTooltip

- Kind: method
- Signature: (self, descriptor, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentAdded

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentCooldownInPercent

- Kind: method
- Signature: (self, key, percent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentCooldownTime

- Kind: method
- Signature: (self, key, timeLeft, isBaseTime, isFlash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentReset

- Kind: method
- Signature: (self, oldIntCD, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentUpdated

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onEquipmentsCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onGunReloadTimeSet

- Kind: method
- Signature: (self, currShellCD, state, skipAutoLoader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onGunSettingsSet

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onMappingChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onNextShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onOptionalDeviceAdded

- Kind: method
- Signature: (self, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onOptionalDeviceUpdated

- Kind: method
- Signature: (self, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onShellsAdded

- Kind: method
- Signature: (self, intCD, descriptor, quantity, _, gunSettings, isInfinite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onShellsUpdated

- Kind: method
- Signature: (self, intCD, quantity, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onSlotBlocked

- Kind: method
- Signature: (self, slotId, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onSlotWaited

- Kind: method
- Signature: (self, slotId, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetCds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetDelayedReload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetEquipmentSlot

- Kind: method
- Signature: (self, idx, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetEquipments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._resetOptDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._setEquipmentKeyHandler

- Kind: method
- Signature: (self, item, bwKey, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._showEquipmentGlow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateActivatedSlot

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateEquipmentGlow

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateEquipmentSlot

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateEquipmentSlotTooltipText

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateOptionalDeviceSlot

- Kind: method
- Signature: (self, idx, optDeviceInBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel._updateShellSlot

- Kind: method
- Signature: (self, idx, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.handleAmmoKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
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
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.onPanelHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel.onPanelShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanel"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_addPassiveAbilitySlotS

- Kind: method
- Signature: (self, idx, iconPath, state, tooltipText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_resetPassiveAbilitiesS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_setPreparedS

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_updateAbilityCostS

- Kind: method
- Signature: (self, idx, cost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_updateAbilityS

- Kind: method
- Signature: (self, idx, stage, count, timeRemaining, maxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta.as_updatePassiveAbilityS

- Kind: method
- Signature: (self, idx, iconPath, state, tooltipText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.ConsumablesPanelMeta.ConsumablesPanelMeta"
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

- 2026-12-13T12:33:35Z | runtime_introspection | Read-only REPL inventory: 97 symbols and 98 relationships.
