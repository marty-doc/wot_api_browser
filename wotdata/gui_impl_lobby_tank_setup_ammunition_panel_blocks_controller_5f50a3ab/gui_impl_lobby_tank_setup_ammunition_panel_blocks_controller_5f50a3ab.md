# gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller runtime API

- Module: gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:02:21Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AmmunitionBlocksController", 
    "HangarAmmunitionBlocksController", 
    "ISettingsCore", 
    "ShellCounterMapping", 
    "TankSetupConstants", 
    "dependency", 
    "prbDispatcherProperty", 
    "tabUpdateFunc"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_createViewModel", 
    "_updateBattleAbilities", 
    "_updateBattleBoosters", 
    "_updateConsumables", 
    "_updateOptDevices", 
    "_updateShells"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._createViewModel

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleAbilities

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateConsumables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateOptDevices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HangarAmmunitionBlocksController__isDisabled", 
    "_updateShells", 
    "prbDispatcher", 
    "settingsCore"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController._HangarAmmunitionBlocksController__isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ShellCounterMapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.tabUpdateFunc

- Kind: function
- Signature: (tabName)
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

- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleAbilities (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleBoosters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateConsumables (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateOptDevices (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController._HangarAmmunitionBlocksController__isDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ShellCounterMapping — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:02:21Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 38 relationships.
