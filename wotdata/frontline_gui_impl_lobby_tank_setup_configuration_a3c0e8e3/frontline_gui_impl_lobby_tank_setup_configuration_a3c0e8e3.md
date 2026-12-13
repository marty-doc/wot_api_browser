# frontline.gui.impl.lobby.tank_setup.configuration runtime API

- Module: frontline.gui.impl.lobby.tank_setup.configuration
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:49Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.tank_setup.configuration

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseDealPanel", 
    "BaseTankSetupTabsController", 
    "BattleAbilityProvider", 
    "EpicBattleDealPanel", 
    "EpicBattleTabs", 
    "EpicBattleTabsController", 
    "absolute_import", 
    "tabUpdateFunc"
  ]
}

### frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_IN_STORAGE", 
    "_MONEY", 
    "_ON_VEHICLE_IN_SETUP", 
    "_itemsCache", 
    "_updateDisabled", 
    "addItem", 
    "removeItem", 
    "updateAutoRenewalState", 
    "updateDealPanelPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel._updateDisabled

- Kind: method
- Signature: (cls, prices, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.addItem

- Kind: method
- Signature: (cls, vehicle, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.removeItem

- Kind: method
- Signature: (cls, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.updateAutoRenewalState

- Kind: method
- Signature: (cls, interactor, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.updateDealPanelPrice

- Kind: method
- Signature: (cls, vehicle, items, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_createViewModel", 
    "_getAllProviders", 
    "_providers", 
    "getProvider"
  ], 
  "bases": [
    "gui.impl.common.tabs_controller.TabsController"
  ]
}

### frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController._createViewModel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController._getAllProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController.getProvider

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleAbilityProvider__epicMetaGameCtrl", 
    "_BattleAbilityProvider__sessionProvider", 
    "_fillStatus", 
    "_getCategoryRank", 
    "_getCriteria", 
    "_getEpicSkills", 
    "_getItemTypeID", 
    "createSlot", 
    "fillArray", 
    "getItemViewModel", 
    "getItemsList", 
    "updateArray", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._fillStatus

- Kind: method
- Signature: (self, model, item, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getCategoryRank

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getItemTypeID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.fillArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.getItemViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.getItemsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.updateArray

- Kind: method
- Signature: (self, array, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

### frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider"
}

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleDealPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "updateDealPanelPrice"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
  ]
}

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleDealPanel.updateDealPanelPrice

- Kind: method
- Signature: (cls, vehicle, items, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleDealPanel"
}

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "BATTLE_ABILITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getAllProviders", 
    "_updateOptDevice", 
    "getDefaultTab", 
    "tabOrderKey"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController._getAllProviders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController"
}

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController._updateOptDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController"
}

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController.getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController"
}

### frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController"
}

### frontline.gui.impl.lobby.tank_setup.configuration.tabUpdateFunc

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

- frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel._updateDisabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.addItem (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.removeItem (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.updateAutoRenewalState (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel.updateDealPanelPrice (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseDealPanel — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController._createViewModel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController._getAllProviders (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController.getProvider (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BaseTankSetupTabsController — INHERITS → gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._fillStatus (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getCategoryRank (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider._getItemTypeID (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.createSlot (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.fillArray (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.getItemViewModel (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.getItemsList (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.updateArray (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider.updateSlot (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.BattleAbilityProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleDealPanel — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleDealPanel.updateDealPanelPrice (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleDealPanel — INHERITS → gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController._getAllProviders (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController._updateOptDevice (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController.getDefaultTab (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController — DECLARES_METHOD → frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController.tabOrderKey (Runtime class dictionary)
- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabsController — INHERITS → gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)
- frontline.gui.impl.lobby.tank_setup.configuration.EpicBattleTabs — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:49Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 30 relationships.
