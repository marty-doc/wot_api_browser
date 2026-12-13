# gui.impl.lobby.lootbox_system.base.submodels.common runtime API

- Module: gui.impl.lobby.lootbox_system.base.submodels.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:59:30Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.impl.lobby.lootbox_system.base.submodels.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BoxInfoModel", 
    "ILootBoxSystemController", 
    "TYPE_CHECKING", 
    "dependency", 
    "getIsAnimationActive", 
    "setIsAnimationActive", 
    "updateAnimationState", 
    "updateBoxesInfoModel"
  ]
}

### gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBoxCategory", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "setBoxCategory", 
    "setBoxesCount", 
    "setBoxesCountToGuaranteed"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel.getBoxCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel.getBoxesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel.setBoxCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel.setBoxesCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel.setBoxesCountToGuaranteed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.lootbox_system.base.submodels.common.getIsAnimationActive

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.common.setIsAnimationActive

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.common.updateAnimationState

- Kind: function
- Signature: (model, ctx, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.lootbox_system.base.submodels.common.updateBoxesInfoModel

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel.getBoxCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel.setBoxCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel.setBoxesCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel.setBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.BoxInfoModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.submodels.common.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.submodels.common — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:30Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 35 relationships.
