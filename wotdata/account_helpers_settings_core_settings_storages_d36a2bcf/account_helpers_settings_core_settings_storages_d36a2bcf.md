# account_helpers.settings_core.settings_storages runtime API

- Module: account_helpers.settings_core.settings_storages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:46Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### account_helpers.settings_core.settings_storages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AimSettingsStorage", 
    "BattleReplay", 
    "BigWorld", 
    "DialogsInterface", 
    "FOVSettingsStorage", 
    "FovExtended", 
    "ISettingsStorage", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MarkersSettingsStorage", 
    "MessengerSettingsStorage", 
    "ServerSettingsStorage", 
    "TimerConfirmDialogMeta", 
    "VideoSettingsStorage", 
    "absolute_import", 
    "adisp_async", 
    "division", 
    "functools", 
    "g_monitorSettings", 
    "messenger_settings", 
    "weakref"
  ]
}

### account_helpers.settings_core.settings_storages.AimSettingsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "apply", 
    "extract"
  ], 
  "bases": [
    "account_helpers.settings_core.settings_storages.ISettingsStorage"
  ]
}

### account_helpers.settings_core.settings_storages.AimSettingsStorage.apply

- Kind: method
- Signature: (self, restartApproved)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.AimSettingsStorage"
}

### account_helpers.settings_core.settings_storages.AimSettingsStorage.extract

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.AimSettingsStorage"
}

### account_helpers.settings_core.settings_storages.FOVSettingsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FOV", 
    "apply", 
    "dynamicFOVEnabled", 
    "proxyDynamicFOVEnabled", 
    "proxyFOV"
  ], 
  "bases": [
    "account_helpers.settings_core.settings_storages.ISettingsStorage"
  ]
}

### account_helpers.settings_core.settings_storages.FOVSettingsStorage.FOV

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.FOVSettingsStorage"
}

### account_helpers.settings_core.settings_storages.FOVSettingsStorage.apply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.FOVSettingsStorage"
}

### account_helpers.settings_core.settings_storages.FOVSettingsStorage.dynamicFOVEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.FOVSettingsStorage"
}

### account_helpers.settings_core.settings_storages.FOVSettingsStorage.proxyDynamicFOVEnabled

- Kind: method
- Signature: (self, option)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.FOVSettingsStorage"
}

### account_helpers.settings_core.settings_storages.FOVSettingsStorage.proxyFOV

- Kind: method
- Signature: (self, option)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.FOVSettingsStorage"
}

### account_helpers.settings_core.settings_storages.FovExtended

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_FovExtended__getActualDefaultVerticalFov", 
    "_FovExtended__instance", 
    "_FovExtended__setEnabled", 
    "_FovExtended__setHorizontalFov", 
    "actualDefaultVerticalFov", 
    "arNormal", 
    "arWide", 
    "calculateVerticalFov", 
    "clampFov", 
    "enabled", 
    "getFovAbsoluteValue", 
    "horizontalFov", 
    "instance", 
    "refreshFov", 
    "resetFov", 
    "setFovByAbsoluteValue", 
    "setFovByMultiplier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.settings_core.settings_storages.FovExtended._FovExtended__getActualDefaultVerticalFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

### account_helpers.settings_core.settings_storages.FovExtended._FovExtended__setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

### account_helpers.settings_core.settings_storages.FovExtended._FovExtended__setHorizontalFov

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

### account_helpers.settings_core.settings_storages.FovExtended.actualDefaultVerticalFov

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

### account_helpers.settings_core.settings_storages.FovExtended.calculateVerticalFov

- Kind: method
- Signature: (horizontalFovValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

### account_helpers.settings_core.settings_storages.FovExtended.clampFov

- Kind: method
- Signature: (fov)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

### account_helpers.settings_core.settings_storages.FovExtended.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

### account_helpers.settings_core.settings_storages.FovExtended.getFovAbsoluteValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

### account_helpers.settings_core.settings_storages.FovExtended.horizontalFov

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

### account_helpers.settings_core.settings_storages.FovExtended.instance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

### account_helpers.settings_core.settings_storages.FovExtended.refreshFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

### account_helpers.settings_core.settings_storages.FovExtended.resetFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

### account_helpers.settings_core.settings_storages.FovExtended.setFovByAbsoluteValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

### account_helpers.settings_core.settings_storages.FovExtended.setFovByMultiplier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.FovExtended"
}

### account_helpers.settings_core.settings_storages.ISettingsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "apply", 
    "clear", 
    "extract", 
    "store"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.settings_core.settings_storages.ISettingsStorage.apply

- Kind: method
- Signature: (self, restartApproved)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.ISettingsStorage"
}

### account_helpers.settings_core.settings_storages.ISettingsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.ISettingsStorage"
}

### account_helpers.settings_core.settings_storages.ISettingsStorage.extract

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.ISettingsStorage"
}

### account_helpers.settings_core.settings_storages.ISettingsStorage.store

- Kind: method
- Signature: (self, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.ISettingsStorage"
}

### account_helpers.settings_core.settings_storages.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.settings_core.settings_storages.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.settings_core.settings_storages.MarkersSettingsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "apply", 
    "extract"
  ], 
  "bases": [
    "account_helpers.settings_core.settings_storages.ISettingsStorage"
  ]
}

### account_helpers.settings_core.settings_storages.MarkersSettingsStorage.apply

- Kind: method
- Signature: (self, restartApproved)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.MarkersSettingsStorage"
}

### account_helpers.settings_core.settings_storages.MarkersSettingsStorage.extract

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.MarkersSettingsStorage"
}

### account_helpers.settings_core.settings_storages.MessengerSettingsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "apply", 
    "clear", 
    "extract", 
    "store"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.settings_core.settings_storages.MessengerSettingsStorage.apply

- Kind: method
- Signature: (self, restartApproved)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.MessengerSettingsStorage"
}

### account_helpers.settings_core.settings_storages.MessengerSettingsStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.MessengerSettingsStorage"
}

### account_helpers.settings_core.settings_storages.MessengerSettingsStorage.extract

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.MessengerSettingsStorage"
}

### account_helpers.settings_core.settings_storages.MessengerSettingsStorage.store

- Kind: method
- Signature: (self, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.MessengerSettingsStorage"
}

### account_helpers.settings_core.settings_storages.ServerSettingsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "apply", 
    "extract"
  ], 
  "bases": [
    "account_helpers.settings_core.settings_storages.ISettingsStorage"
  ]
}

### account_helpers.settings_core.settings_storages.ServerSettingsStorage.apply

- Kind: method
- Signature: (self, restartApproved)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.ServerSettingsStorage"
}

### account_helpers.settings_core.settings_storages.ServerSettingsStorage.extract

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.ServerSettingsStorage"
}

### account_helpers.settings_core.settings_storages.TimerConfirmDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta"
  ]
}

### account_helpers.settings_core.settings_storages.VideoSettingsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "apply", 
    "borderlessSize", 
    "monitor", 
    "refreshRate", 
    "resolution", 
    "videoMode", 
    "videoModeForAdapterOutputIndex", 
    "windowMode", 
    "windowSize"
  ], 
  "bases": [
    "account_helpers.settings_core.settings_storages.ISettingsStorage"
  ]
}

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.apply

- Kind: method
- Signature: (self, restartApproved)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.borderlessSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.monitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.refreshRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.resolution

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.videoMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.videoModeForAdapterOutputIndex

- Kind: method
- Signature: (self, adapterOutputIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.windowMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

### account_helpers.settings_core.settings_storages.VideoSettingsStorage.windowSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "account_helpers.settings_core.settings_storages.VideoSettingsStorage"
}

### account_helpers.settings_core.settings_storages.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.settings_core.settings_storages.g_monitorSettings

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_MonitorSettings__monitorChanged", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_MonitorSettings__suitableVideoModes", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_MonitorSettings__suitableWindowSizes", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_MonitorSettings__currentMonitorIdx", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.settings_core.settings_storages.AimSettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.AimSettingsStorage.apply (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.AimSettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.AimSettingsStorage.extract (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.AimSettingsStorage — INHERITS → account_helpers.settings_core.settings_storages.ISettingsStorage (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.FOVSettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.FOVSettingsStorage.apply (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FOVSettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.FOVSettingsStorage.proxyDynamicFOVEnabled (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FOVSettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.FOVSettingsStorage.proxyFOV (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FOVSettingsStorage — DECLARES_PROPERTY → account_helpers.settings_core.settings_storages.FOVSettingsStorage.FOV (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.FOVSettingsStorage — DECLARES_PROPERTY → account_helpers.settings_core.settings_storages.FOVSettingsStorage.dynamicFOVEnabled (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.FOVSettingsStorage — INHERITS → account_helpers.settings_core.settings_storages.ISettingsStorage (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.FovExtended — DECLARES_METHOD → account_helpers.settings_core.settings_storages.FovExtended._FovExtended__getActualDefaultVerticalFov (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended — DECLARES_METHOD → account_helpers.settings_core.settings_storages.FovExtended._FovExtended__setEnabled (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended — DECLARES_METHOD → account_helpers.settings_core.settings_storages.FovExtended._FovExtended__setHorizontalFov (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended — DECLARES_METHOD → account_helpers.settings_core.settings_storages.FovExtended.calculateVerticalFov (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended — DECLARES_METHOD → account_helpers.settings_core.settings_storages.FovExtended.clampFov (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended — DECLARES_METHOD → account_helpers.settings_core.settings_storages.FovExtended.getFovAbsoluteValue (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended — DECLARES_METHOD → account_helpers.settings_core.settings_storages.FovExtended.instance (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended — DECLARES_METHOD → account_helpers.settings_core.settings_storages.FovExtended.refreshFov (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended — DECLARES_METHOD → account_helpers.settings_core.settings_storages.FovExtended.resetFov (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended — DECLARES_METHOD → account_helpers.settings_core.settings_storages.FovExtended.setFovByAbsoluteValue (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended — DECLARES_METHOD → account_helpers.settings_core.settings_storages.FovExtended.setFovByMultiplier (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.FovExtended — DECLARES_PROPERTY → account_helpers.settings_core.settings_storages.FovExtended.actualDefaultVerticalFov (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.FovExtended — DECLARES_PROPERTY → account_helpers.settings_core.settings_storages.FovExtended.enabled (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.FovExtended — DECLARES_PROPERTY → account_helpers.settings_core.settings_storages.FovExtended.horizontalFov (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.FovExtended — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.ISettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.ISettingsStorage.apply (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.ISettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.ISettingsStorage.clear (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.ISettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.ISettingsStorage.extract (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.ISettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.ISettingsStorage.store (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.ISettingsStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.MarkersSettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.MarkersSettingsStorage.apply (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.MarkersSettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.MarkersSettingsStorage.extract (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.MarkersSettingsStorage — INHERITS → account_helpers.settings_core.settings_storages.ISettingsStorage (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.MessengerSettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.MessengerSettingsStorage.apply (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.MessengerSettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.MessengerSettingsStorage.clear (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.MessengerSettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.MessengerSettingsStorage.extract (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.MessengerSettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.MessengerSettingsStorage.store (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.MessengerSettingsStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.ServerSettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.ServerSettingsStorage.apply (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.ServerSettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.ServerSettingsStorage.extract (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.ServerSettingsStorage — INHERITS → account_helpers.settings_core.settings_storages.ISettingsStorage (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.TimerConfirmDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta (Runtime class __bases__)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.VideoSettingsStorage.apply (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage — DECLARES_METHOD → account_helpers.settings_core.settings_storages.VideoSettingsStorage.videoModeForAdapterOutputIndex (Runtime class dictionary)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage — DECLARES_PROPERTY → account_helpers.settings_core.settings_storages.VideoSettingsStorage.borderlessSize (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage — DECLARES_PROPERTY → account_helpers.settings_core.settings_storages.VideoSettingsStorage.monitor (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage — DECLARES_PROPERTY → account_helpers.settings_core.settings_storages.VideoSettingsStorage.refreshRate (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage — DECLARES_PROPERTY → account_helpers.settings_core.settings_storages.VideoSettingsStorage.resolution (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage — DECLARES_PROPERTY → account_helpers.settings_core.settings_storages.VideoSettingsStorage.videoMode (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage — DECLARES_PROPERTY → account_helpers.settings_core.settings_storages.VideoSettingsStorage.windowMode (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage — DECLARES_PROPERTY → account_helpers.settings_core.settings_storages.VideoSettingsStorage.windowSize (Runtime property descriptor)
- account_helpers.settings_core.settings_storages.VideoSettingsStorage — INHERITS → account_helpers.settings_core.settings_storages.ISettingsStorage (Runtime class __bases__)
- account_helpers.settings_core.settings_storages — EXPOSES_RUNTIME_INSTANCE → gui.shared.utils.monitor_settings.MonitorSettings (Instance found in module global namespace)
- account_helpers.settings_core.settings_storages — IMPORTS → BattleReplay (Runtime module namespace reference)
- account_helpers.settings_core.settings_storages — IMPORTS → BigWorld (Runtime module namespace reference)
- account_helpers.settings_core.settings_storages — IMPORTS → functools (Runtime module namespace reference)
- account_helpers.settings_core.settings_storages — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- account_helpers.settings_core.settings_storages — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:09Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 57 relationships.
