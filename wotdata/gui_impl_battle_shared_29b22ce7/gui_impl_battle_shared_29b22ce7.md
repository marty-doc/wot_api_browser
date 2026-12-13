# gui.impl.battle.shared runtime API

- Module: gui.impl.battle.shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:34Z
- Symbols: 122
- Resources: 0

## Runtime symbols

### gui.impl.battle.shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AutoLoaderClipPresenter", 
    "CassetteClipPresenter", 
    "ComponentSettings", 
    "ControllableReloadPresenter", 
    "CrosshairStatePresenter", 
    "ExtraShotClipPresenter", 
    "GunStatePresenter", 
    "R", 
    "ScopeTemplates", 
    "ShellCalibrationClipPresenter", 
    "UnlimitedClipPresenter", 
    "VehicleMechanicsWidgetsPresenter", 
    "absolute_import", 
    "clip", 
    "crosshair", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "vehicle", 
    "vehicle_mechanics"
  ]
}

### gui.impl.battle.shared.AutoLoaderClipPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_AutoLoaderClipPresenter__applyAutoload", 
    "_AutoLoaderClipPresenter__applyBoost", 
    "_AutoLoaderClipPresenter__applyGunSettings", 
    "_AutoLoaderClipPresenter__applyQuantity", 
    "_AutoLoaderClipPresenter__applyShellLoading", 
    "_AutoLoaderClipPresenter__onBoostUpdated", 
    "_AutoLoaderClipPresenter__onCurrentShellChanged", 
    "_AutoLoaderClipPresenter__onCurrentShellReset", 
    "_AutoLoaderClipPresenter__onGunAutoReloadTimeSet", 
    "_AutoLoaderClipPresenter__onGunReloadTimeSet", 
    "_AutoLoaderClipPresenter__onGunSettingsSet", 
    "_AutoLoaderClipPresenter__onShellsCleared", 
    "_AutoLoaderClipPresenter__onShellsUpdated", 
    "_AutoLoaderClipPresenter__sessionProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__applyAutoload

- Kind: method
- Signature: (self, snapshot, stunned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__applyBoost

- Kind: method
- Signature: (self, state, stateDuration, stateTotalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__applyGunSettings

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__applyQuantity

- Kind: method
- Signature: (self, quantityInClip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__applyShellLoading

- Kind: method
- Signature: (self, snapshot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onBoostUpdated

- Kind: method
- Signature: (self, state, stateDuration, stateTotalTime, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onCurrentShellReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onGunAutoReloadTimeSet

- Kind: method
- Signature: (self, timeState, _, stunned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onGunReloadTimeSet

- Kind: method
- Signature: (self, _, state, skipAutoLoader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onGunSettingsSet

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onShellsCleared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onShellsUpdated

- Kind: method
- Signature: (self, intCD, quantity, quantityInClip, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.AutoLoaderClipPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.AutoLoaderClipPresenter._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.AutoLoaderClipPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.AutoLoaderClipPresenter"
}

### gui.impl.battle.shared.CassetteClipPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_CassetteClipPresenter__applyAmmoStock", 
    "_CassetteClipPresenter__applyGunSettings", 
    "_CassetteClipPresenter__computeClipState", 
    "_CassetteClipPresenter__onCurrentShellChanged", 
    "_CassetteClipPresenter__onCurrentShellReset", 
    "_CassetteClipPresenter__onGunSettingsSet", 
    "_CassetteClipPresenter__onShellsUpdated", 
    "_CassetteClipPresenter__sessionProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.battle.shared.CassetteClipPresenter._CassetteClipPresenter__applyAmmoStock

- Kind: method
- Signature: (self, quantityInClip, clipState, clipReloaded)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.CassetteClipPresenter"
}

### gui.impl.battle.shared.CassetteClipPresenter._CassetteClipPresenter__applyGunSettings

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.CassetteClipPresenter"
}

### gui.impl.battle.shared.CassetteClipPresenter._CassetteClipPresenter__computeClipState

- Kind: method
- Signature: (self, quantityInClip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.CassetteClipPresenter"
}

### gui.impl.battle.shared.CassetteClipPresenter._CassetteClipPresenter__onCurrentShellChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.CassetteClipPresenter"
}

### gui.impl.battle.shared.CassetteClipPresenter._CassetteClipPresenter__onCurrentShellReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.CassetteClipPresenter"
}

### gui.impl.battle.shared.CassetteClipPresenter._CassetteClipPresenter__onGunSettingsSet

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.CassetteClipPresenter"
}

### gui.impl.battle.shared.CassetteClipPresenter._CassetteClipPresenter__onShellsUpdated

- Kind: method
- Signature: (self, intCD, quantity, quantityInClip, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.CassetteClipPresenter"
}

### gui.impl.battle.shared.CassetteClipPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.CassetteClipPresenter"
}

### gui.impl.battle.shared.CassetteClipPresenter._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.CassetteClipPresenter"
}

### gui.impl.battle.shared.CassetteClipPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.CassetteClipPresenter"
}

### gui.impl.battle.shared.ComponentSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.impl.battle.shared.ControllableReloadPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_ControllableReloadPresenter__applyAutoload", 
    "_ControllableReloadPresenter__applyControllableReloadFlag", 
    "_ControllableReloadPresenter__applyGunSettings", 
    "_ControllableReloadPresenter__applyQuantity", 
    "_ControllableReloadPresenter__computeClipState", 
    "_ControllableReloadPresenter__onCurrentShellChanged", 
    "_ControllableReloadPresenter__onCurrentShellReset", 
    "_ControllableReloadPresenter__onGunAutoReloadTimeSet", 
    "_ControllableReloadPresenter__onGunSettingsSet", 
    "_ControllableReloadPresenter__onShellsUpdated", 
    "_ControllableReloadPresenter__sessionProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__applyAutoload

- Kind: method
- Signature: (self, snapshot, stationaryState, isSlowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ControllableReloadPresenter"
}

### gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__applyControllableReloadFlag

- Kind: method
- Signature: (self, stationaryState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ControllableReloadPresenter"
}

### gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__applyGunSettings

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ControllableReloadPresenter"
}

### gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__applyQuantity

- Kind: method
- Signature: (self, quantityInClip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ControllableReloadPresenter"
}

### gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__computeClipState

- Kind: method
- Signature: (self, quantityInClip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ControllableReloadPresenter"
}

### gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__onCurrentShellChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ControllableReloadPresenter"
}

### gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__onCurrentShellReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ControllableReloadPresenter"
}

### gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__onGunAutoReloadTimeSet

- Kind: method
- Signature: (self, timeState, stationaryState, isSlowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ControllableReloadPresenter"
}

### gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__onGunSettingsSet

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ControllableReloadPresenter"
}

### gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__onShellsUpdated

- Kind: method
- Signature: (self, _, __, quantityInClip, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ControllableReloadPresenter"
}

### gui.impl.battle.shared.ControllableReloadPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ControllableReloadPresenter"
}

### gui.impl.battle.shared.ControllableReloadPresenter._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ControllableReloadPresenter"
}

### gui.impl.battle.shared.ControllableReloadPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.ControllableReloadPresenter"
}

### gui.impl.battle.shared.CrosshairStatePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_CrosshairStatePresenter__getTypeByID", 
    "_CrosshairStatePresenter__onCrosshairViewChanged", 
    "_CrosshairStatePresenter__onCrosshairZoomFactorChanged", 
    "_CrosshairStatePresenter__sessionProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.battle.shared.CrosshairStatePresenter._CrosshairStatePresenter__getTypeByID

- Kind: method
- Signature: (viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.CrosshairStatePresenter"
}

### gui.impl.battle.shared.CrosshairStatePresenter._CrosshairStatePresenter__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.CrosshairStatePresenter"
}

### gui.impl.battle.shared.CrosshairStatePresenter._CrosshairStatePresenter__onCrosshairZoomFactorChanged

- Kind: method
- Signature: (self, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.CrosshairStatePresenter"
}

### gui.impl.battle.shared.CrosshairStatePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.CrosshairStatePresenter"
}

### gui.impl.battle.shared.CrosshairStatePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.CrosshairStatePresenter"
}

### gui.impl.battle.shared.CrosshairStatePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.CrosshairStatePresenter"
}

### gui.impl.battle.shared.ExtraShotClipPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ExtraShotClipPresenter__applyAmmoStock", 
    "_ExtraShotClipPresenter__applyGunSettings", 
    "_ExtraShotClipPresenter__computeClipState", 
    "_ExtraShotClipPresenter__onCurrentShellChanged", 
    "_ExtraShotClipPresenter__onCurrentShellReset", 
    "_ExtraShotClipPresenter__onGunSettingsSet", 
    "_ExtraShotClipPresenter__onShellsUpdated", 
    "_ExtraShotClipPresenter__sessionProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.battle.shared.ExtraShotClipPresenter._ExtraShotClipPresenter__applyAmmoStock

- Kind: method
- Signature: (self, quantityInClip, clipState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ExtraShotClipPresenter"
}

### gui.impl.battle.shared.ExtraShotClipPresenter._ExtraShotClipPresenter__applyGunSettings

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ExtraShotClipPresenter"
}

### gui.impl.battle.shared.ExtraShotClipPresenter._ExtraShotClipPresenter__computeClipState

- Kind: method
- Signature: (self, quantityInClip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ExtraShotClipPresenter"
}

### gui.impl.battle.shared.ExtraShotClipPresenter._ExtraShotClipPresenter__onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ExtraShotClipPresenter"
}

### gui.impl.battle.shared.ExtraShotClipPresenter._ExtraShotClipPresenter__onCurrentShellReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ExtraShotClipPresenter"
}

### gui.impl.battle.shared.ExtraShotClipPresenter._ExtraShotClipPresenter__onGunSettingsSet

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ExtraShotClipPresenter"
}

### gui.impl.battle.shared.ExtraShotClipPresenter._ExtraShotClipPresenter__onShellsUpdated

- Kind: method
- Signature: (self, intCD, quantity, quantityInClip, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ExtraShotClipPresenter"
}

### gui.impl.battle.shared.ExtraShotClipPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ExtraShotClipPresenter"
}

### gui.impl.battle.shared.ExtraShotClipPresenter._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ExtraShotClipPresenter"
}

### gui.impl.battle.shared.ExtraShotClipPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.ExtraShotClipPresenter"
}

### gui.impl.battle.shared.GunStatePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_GunStatePresenter__applyGunSettings", 
    "_GunStatePresenter__applyReloadState", 
    "_GunStatePresenter__disablePresenter", 
    "_GunStatePresenter__onCurrentShellChanged", 
    "_GunStatePresenter__onGunReloadTimeSet", 
    "_GunStatePresenter__onGunSettingsSet", 
    "_GunStatePresenter__onShellsCleared", 
    "_GunStatePresenter__onShellsUpdated", 
    "_GunStatePresenter__onSwitchToPostmortem", 
    "_GunStatePresenter__resetModel", 
    "_GunStatePresenter__resolveGunType", 
    "_GunStatePresenter__resolveReloadingType", 
    "_GunStatePresenter__sessionProvider", 
    "_GunStatePresenter__setUpPresenter", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__applyGunSettings

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__applyReloadState

- Kind: method
- Signature: (self, snapshot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__disablePresenter

- Kind: method
- Signature: (self, reloadingType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__onGunReloadTimeSet

- Kind: method
- Signature: (self, _, state, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__onGunSettingsSet

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__onShellsCleared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__onShellsUpdated

- Kind: method
- Signature: (self, intCD, quantity, quantityInClip, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__onSwitchToPostmortem

- Kind: method
- Signature: (self, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__resetModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__resolveGunType

- Kind: method
- Signature: (gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__resolveReloadingType

- Kind: method
- Signature: (gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__setUpPresenter

- Kind: method
- Signature: (self, reloadingType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.GunStatePresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.GunStatePresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_ShellCalibrationClipPresenter__applyAmmoStock", 
    "_ShellCalibrationClipPresenter__applyCalibrationState", 
    "_ShellCalibrationClipPresenter__applyGunSettings", 
    "_ShellCalibrationClipPresenter__computeClipState", 
    "_ShellCalibrationClipPresenter__onCurrentShellChanged", 
    "_ShellCalibrationClipPresenter__onCurrentShellReset", 
    "_ShellCalibrationClipPresenter__onGunSettingsSet", 
    "_ShellCalibrationClipPresenter__onShellsUpdated", 
    "_ShellCalibrationClipPresenter__resetCalibrationState", 
    "_ShellCalibrationClipPresenter__sessionProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "lateSubscribeTo", 
    "onEventsContainerDestroy", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTransition", 
    "subscribeTo", 
    "unsubscribeFrom", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__applyAmmoStock

- Kind: method
- Signature: (self, quantity, quantityInClip, clipState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__applyCalibrationState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__applyGunSettings

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__computeClipState

- Kind: method
- Signature: (self, quantityInClip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onCurrentShellReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onGunSettingsSet

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onShellsUpdated

- Kind: method
- Signature: (self, intCD, quantity, quantityInClip, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__resetCalibrationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter.onEventsContainerDestroy

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter.subscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter.unsubscribeFrom

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.ShellCalibrationClipPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.ShellCalibrationClipPresenter"
}

### gui.impl.battle.shared.UnlimitedClipPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_UnlimitedClipPresenter__applyGunSettings", 
    "_UnlimitedClipPresenter__onGunSettingsSet", 
    "_UnlimitedClipPresenter__sessionProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.battle.shared.UnlimitedClipPresenter._UnlimitedClipPresenter__applyGunSettings

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.UnlimitedClipPresenter"
}

### gui.impl.battle.shared.UnlimitedClipPresenter._UnlimitedClipPresenter__onGunSettingsSet

- Kind: method
- Signature: (self, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.UnlimitedClipPresenter"
}

### gui.impl.battle.shared.UnlimitedClipPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.UnlimitedClipPresenter"
}

### gui.impl.battle.shared.UnlimitedClipPresenter._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.UnlimitedClipPresenter"
}

### gui.impl.battle.shared.UnlimitedClipPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.UnlimitedClipPresenter"
}

### gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleMechanicsWidgetsPresenter__enableComponent", 
    "_VehicleMechanicsWidgetsPresenter__onSwitchToPostmortem", 
    "_VehicleMechanicsWidgetsPresenter__onVehicleControlling", 
    "_VehicleMechanicsWidgetsPresenter__sessionProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_getEvents", 
    "_onLoaded", 
    "onTrackedMechanicsUpdate", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher", 
    "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView"
  ]
}

### gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter._VehicleMechanicsWidgetsPresenter__enableComponent

- Kind: method
- Signature: (self, value, resId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter._VehicleMechanicsWidgetsPresenter__onSwitchToPostmortem

- Kind: method
- Signature: (self, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter._VehicleMechanicsWidgetsPresenter__onVehicleControlling

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter.onTrackedMechanicsUpdate

- Kind: method
- Signature: (self, mechanics)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter"
}

### gui.impl.battle.shared.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.shared.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.shared.getViewSettings

- Kind: function
- Signature: ()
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

- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__applyAutoload (Runtime class dictionary)
- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__applyBoost (Runtime class dictionary)
- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__applyGunSettings (Runtime class dictionary)
- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__applyQuantity (Runtime class dictionary)
- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__applyShellLoading (Runtime class dictionary)
- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onBoostUpdated (Runtime class dictionary)
- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onCurrentShellReset (Runtime class dictionary)
- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onGunAutoReloadTimeSet (Runtime class dictionary)
- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onGunReloadTimeSet (Runtime class dictionary)
- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onGunSettingsSet (Runtime class dictionary)
- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onShellsCleared (Runtime class dictionary)
- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.AutoLoaderClipPresenter._AutoLoaderClipPresenter__onShellsUpdated (Runtime class dictionary)
- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.AutoLoaderClipPresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.AutoLoaderClipPresenter._initialize (Runtime class dictionary)
- gui.impl.battle.shared.AutoLoaderClipPresenter — DECLARES_PROPERTY → gui.impl.battle.shared.AutoLoaderClipPresenter.viewModel (Runtime property descriptor)
- gui.impl.battle.shared.AutoLoaderClipPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.battle.shared.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.CassetteClipPresenter._CassetteClipPresenter__applyAmmoStock (Runtime class dictionary)
- gui.impl.battle.shared.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.CassetteClipPresenter._CassetteClipPresenter__applyGunSettings (Runtime class dictionary)
- gui.impl.battle.shared.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.CassetteClipPresenter._CassetteClipPresenter__computeClipState (Runtime class dictionary)
- gui.impl.battle.shared.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.CassetteClipPresenter._CassetteClipPresenter__onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.shared.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.CassetteClipPresenter._CassetteClipPresenter__onCurrentShellReset (Runtime class dictionary)
- gui.impl.battle.shared.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.CassetteClipPresenter._CassetteClipPresenter__onGunSettingsSet (Runtime class dictionary)
- gui.impl.battle.shared.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.CassetteClipPresenter._CassetteClipPresenter__onShellsUpdated (Runtime class dictionary)
- gui.impl.battle.shared.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.CassetteClipPresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.shared.CassetteClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.CassetteClipPresenter._initialize (Runtime class dictionary)
- gui.impl.battle.shared.CassetteClipPresenter — DECLARES_PROPERTY → gui.impl.battle.shared.CassetteClipPresenter.viewModel (Runtime property descriptor)
- gui.impl.battle.shared.CassetteClipPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.battle.shared.ComponentSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.impl.battle.shared.ControllableReloadPresenter — DECLARES_METHOD → gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__applyAutoload (Runtime class dictionary)
- gui.impl.battle.shared.ControllableReloadPresenter — DECLARES_METHOD → gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__applyControllableReloadFlag (Runtime class dictionary)
- gui.impl.battle.shared.ControllableReloadPresenter — DECLARES_METHOD → gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__applyGunSettings (Runtime class dictionary)
- gui.impl.battle.shared.ControllableReloadPresenter — DECLARES_METHOD → gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__applyQuantity (Runtime class dictionary)
- gui.impl.battle.shared.ControllableReloadPresenter — DECLARES_METHOD → gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__computeClipState (Runtime class dictionary)
- gui.impl.battle.shared.ControllableReloadPresenter — DECLARES_METHOD → gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.shared.ControllableReloadPresenter — DECLARES_METHOD → gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__onCurrentShellReset (Runtime class dictionary)
- gui.impl.battle.shared.ControllableReloadPresenter — DECLARES_METHOD → gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__onGunAutoReloadTimeSet (Runtime class dictionary)
- gui.impl.battle.shared.ControllableReloadPresenter — DECLARES_METHOD → gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__onGunSettingsSet (Runtime class dictionary)
- gui.impl.battle.shared.ControllableReloadPresenter — DECLARES_METHOD → gui.impl.battle.shared.ControllableReloadPresenter._ControllableReloadPresenter__onShellsUpdated (Runtime class dictionary)
- gui.impl.battle.shared.ControllableReloadPresenter — DECLARES_METHOD → gui.impl.battle.shared.ControllableReloadPresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.shared.ControllableReloadPresenter — DECLARES_METHOD → gui.impl.battle.shared.ControllableReloadPresenter._initialize (Runtime class dictionary)
- gui.impl.battle.shared.ControllableReloadPresenter — DECLARES_PROPERTY → gui.impl.battle.shared.ControllableReloadPresenter.viewModel (Runtime property descriptor)
- gui.impl.battle.shared.ControllableReloadPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.battle.shared.CrosshairStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.CrosshairStatePresenter._CrosshairStatePresenter__getTypeByID (Runtime class dictionary)
- gui.impl.battle.shared.CrosshairStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.CrosshairStatePresenter._CrosshairStatePresenter__onCrosshairViewChanged (Runtime class dictionary)
- gui.impl.battle.shared.CrosshairStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.CrosshairStatePresenter._CrosshairStatePresenter__onCrosshairZoomFactorChanged (Runtime class dictionary)
- gui.impl.battle.shared.CrosshairStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.CrosshairStatePresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.shared.CrosshairStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.CrosshairStatePresenter._onLoading (Runtime class dictionary)
- gui.impl.battle.shared.CrosshairStatePresenter — DECLARES_PROPERTY → gui.impl.battle.shared.CrosshairStatePresenter.viewModel (Runtime property descriptor)
- gui.impl.battle.shared.CrosshairStatePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.battle.shared.ExtraShotClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ExtraShotClipPresenter._ExtraShotClipPresenter__applyAmmoStock (Runtime class dictionary)
- gui.impl.battle.shared.ExtraShotClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ExtraShotClipPresenter._ExtraShotClipPresenter__applyGunSettings (Runtime class dictionary)
- gui.impl.battle.shared.ExtraShotClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ExtraShotClipPresenter._ExtraShotClipPresenter__computeClipState (Runtime class dictionary)
- gui.impl.battle.shared.ExtraShotClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ExtraShotClipPresenter._ExtraShotClipPresenter__onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.shared.ExtraShotClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ExtraShotClipPresenter._ExtraShotClipPresenter__onCurrentShellReset (Runtime class dictionary)
- gui.impl.battle.shared.ExtraShotClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ExtraShotClipPresenter._ExtraShotClipPresenter__onGunSettingsSet (Runtime class dictionary)
- gui.impl.battle.shared.ExtraShotClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ExtraShotClipPresenter._ExtraShotClipPresenter__onShellsUpdated (Runtime class dictionary)
- gui.impl.battle.shared.ExtraShotClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ExtraShotClipPresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.shared.ExtraShotClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ExtraShotClipPresenter._initialize (Runtime class dictionary)
- gui.impl.battle.shared.ExtraShotClipPresenter — DECLARES_PROPERTY → gui.impl.battle.shared.ExtraShotClipPresenter.viewModel (Runtime property descriptor)
- gui.impl.battle.shared.ExtraShotClipPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__applyGunSettings (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__applyReloadState (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__disablePresenter (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__onGunReloadTimeSet (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__onGunSettingsSet (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__onShellsCleared (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__onShellsUpdated (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__onSwitchToPostmortem (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__resetModel (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__resolveGunType (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__resolveReloadingType (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._GunStatePresenter__setUpPresenter (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._finalize (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_METHOD → gui.impl.battle.shared.GunStatePresenter._onLoading (Runtime class dictionary)
- gui.impl.battle.shared.GunStatePresenter — DECLARES_PROPERTY → gui.impl.battle.shared.GunStatePresenter.viewModel (Runtime property descriptor)
- gui.impl.battle.shared.GunStatePresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__applyAmmoStock (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__applyCalibrationState (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__applyGunSettings (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__computeClipState (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onCurrentShellReset (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onGunSettingsSet (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__onShellsUpdated (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter._ShellCalibrationClipPresenter__resetCalibrationState (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter._finalize (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter._initialize (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter.lateSubscribeTo (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter.onEventsContainerDestroy (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter.onMechanicComponentCatching (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter.onMechanicComponentReleasing (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter.onStateObservation (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter.onStatePrepared (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter.onStateTransition (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter.subscribeTo (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.ShellCalibrationClipPresenter.unsubscribeFrom (Runtime class dictionary)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — DECLARES_PROPERTY → gui.impl.battle.shared.ShellCalibrationClipPresenter.viewModel (Runtime property descriptor)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- gui.impl.battle.shared.ShellCalibrationClipPresenter — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.impl.battle.shared.UnlimitedClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.UnlimitedClipPresenter._UnlimitedClipPresenter__applyGunSettings (Runtime class dictionary)
- gui.impl.battle.shared.UnlimitedClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.UnlimitedClipPresenter._UnlimitedClipPresenter__onGunSettingsSet (Runtime class dictionary)
- gui.impl.battle.shared.UnlimitedClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.UnlimitedClipPresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.shared.UnlimitedClipPresenter — DECLARES_METHOD → gui.impl.battle.shared.UnlimitedClipPresenter._initialize (Runtime class dictionary)
- gui.impl.battle.shared.UnlimitedClipPresenter — DECLARES_PROPERTY → gui.impl.battle.shared.UnlimitedClipPresenter.viewModel (Runtime property descriptor)
- gui.impl.battle.shared.UnlimitedClipPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter._VehicleMechanicsWidgetsPresenter__enableComponent (Runtime class dictionary)
- gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter._VehicleMechanicsWidgetsPresenter__onSwitchToPostmortem (Runtime class dictionary)
- gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter._VehicleMechanicsWidgetsPresenter__onVehicleControlling (Runtime class dictionary)
- gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter._finalize (Runtime class dictionary)
- gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter._getChildComponents (Runtime class dictionary)
- gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter._onLoaded (Runtime class dictionary)
- gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter — DECLARES_METHOD → gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter.onTrackedMechanicsUpdate (Runtime class dictionary)
- gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter — DECLARES_PROPERTY → gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter.viewModel (Runtime property descriptor)
- gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.battle.shared.VehicleMechanicsWidgetsPresenter — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView (Runtime class __bases__)
- gui.impl.battle.shared — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.battle.shared — IMPORTS → gui.impl.battle.shared.clip (Runtime module namespace reference)
- gui.impl.battle.shared — IMPORTS → gui.impl.battle.shared.crosshair (Runtime module namespace reference)
- gui.impl.battle.shared — IMPORTS → gui.impl.battle.shared.vehicle (Runtime module namespace reference)
- gui.impl.battle.shared — IMPORTS → gui.impl.battle.shared.vehicle_mechanics (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:34Z | runtime_introspection | Read-only REPL inventory: 122 symbols and 128 relationships.
