# frontline.gui.impl.lobby.presenters.frontline_loadout_presenter runtime API

- Module: frontline.gui.impl.lobby.presenters.frontline_loadout_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:32Z
- Symbols: 148
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ConsumablesPresenter", 
    "EquipmentsPresenter", 
    "FLHangarAmmunitionGroupsController", 
    "FrontlineAbilityPresenter", 
    "FrontlineConst", 
    "FrontlineLoadoutPresenter", 
    "FrontlineShellsPresenter", 
    "IAppLoader", 
    "InstructionsPresenter", 
    "LoadoutPresenter", 
    "R", 
    "ShellsPresenter", 
    "TOOLTIPS_CONSTANTS", 
    "_FrontlineLoadoutStatesObserver", 
    "_LoadoutStatesObserver", 
    "absolute_import", 
    "dependency", 
    "getLobbyStateMachine", 
    "typing"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ConsumablesPresenter__onAdd", 
    "_ConsumablesPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getCallbacks", 
    "_getEvents", 
    "_onRevertItem", 
    "_updateModel", 
    "createSlotActions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter._ConsumablesPresenter__onAdd

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_EquipmentsPresenter__itemsCache", 
    "_EquipmentsPresenter__onDeconstructed", 
    "_EquipmentsPresenter__onDemountItem", 
    "_EquipmentsPresenter__onGetMoreCurrency", 
    "_EquipmentsPresenter__onUpgradeItem", 
    "_EquipmentsPresenter__onWotPlusStatusChanged", 
    "_EquipmentsPresenter__wallet", 
    "_EquipmentsPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getCallbacks", 
    "_getEvents", 
    "_onRevertItem", 
    "_updateModel", 
    "createSlotActions", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onDeconstructed

- Kind: method
- Signature: (self, deconstructedItemsOnVehicle, upgradItemPair)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onDemountItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onGetMoreCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onUpgradeItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onWotPlusStatusChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FLHangarAmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_FLHangarAmmunitionGroupsController__epicMetaGameCtrl", 
    "_getGroups"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FLHangarAmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FLHangarAmmunitionGroupsController"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_FrontlineAbilityPresenter__applyAbilitiesToTypeSettings", 
    "_FrontlineAbilityPresenter__epicController", 
    "_FrontlineAbilityPresenter__fillDetailsSkillLevels", 
    "_FrontlineAbilityPresenter__getCurrentLayoutItem", 
    "_FrontlineAbilityPresenter__itemsCache", 
    "_FrontlineAbilityPresenter__onApplyToTypeChanged", 
    "_FrontlineAbilityPresenter__onBattleAbilitiesUpdated", 
    "_FrontlineAbilityPresenter__onChangedVehicle", 
    "_FrontlineAbilityPresenter__onCurrentAbilityLevelChanged", 
    "_FrontlineAbilityPresenter__onDealCancelled", 
    "_FrontlineAbilityPresenter__onEpicUpdated", 
    "_FrontlineAbilityPresenter__onGameModeStatusChange", 
    "_FrontlineAbilityPresenter__updateDetails", 
    "_FrontlineAbilityPresenter__updateProvider", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getEvents", 
    "_getKeySettings", 
    "_getSlotIdxByCategory", 
    "_onAdd", 
    "_onRevertItem", 
    "_onSlotSelected", 
    "_revertItem", 
    "_selectItem", 
    "_update", 
    "_updateModel", 
    "_vehicle", 
    "createSlotActions", 
    "createToolTipContent", 
    "updateBlock"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__applyAbilitiesToTypeSettings

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__fillDetailsSkillLevels

- Kind: method
- Signature: (self, levels, skillData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__getCurrentLayoutItem

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onApplyToTypeChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onBattleAbilitiesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onChangedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onCurrentAbilityLevelChanged

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onDealCancelled

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onEpicUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onGameModeStatusChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__updateDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__updateProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._getSlotIdxByCategory

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._onAdd

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._onSlotSelected

- Kind: method
- Signature: (self, slotIndex, sectionName, sectionSwitched)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._revertItem

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._selectItem

- Kind: method
- Signature: (self, slotID, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._updateModel

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter.updateBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE_ABILITIES", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineConst._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineConst"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineLoadoutPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_createAmmunitionGroupsController", 
    "_getChildComponents", 
    "createToolTip"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineLoadoutPresenter._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineLoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineLoadoutPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineLoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineLoadoutPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineLoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineShellsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isShellState"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineShellsPresenter.isShellState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineShellsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_InstructionsPresenter__onAdd", 
    "_InstructionsPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getCallbacks", 
    "_getEvents", 
    "_onRevertItem", 
    "_updateInteractor", 
    "_updateModel", 
    "createSlotActions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter._InstructionsPresenter__onAdd

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter._updateInteractor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_LoadoutPresenter__canChangeVehicle", 
    "_LoadoutPresenter__createVehicleCopy", 
    "_LoadoutPresenter__createVehicleItem", 
    "_LoadoutPresenter__doChangeSetupIndex", 
    "_LoadoutPresenter__getVehicle", 
    "_LoadoutPresenter__isAmmunitionPanelDisabled", 
    "_LoadoutPresenter__isNewSetupLayoutIndexValid", 
    "_LoadoutPresenter__itemsCache", 
    "_LoadoutPresenter__loadoutController", 
    "_LoadoutPresenter__onAcceptComplete", 
    "_LoadoutPresenter__onCacheResync", 
    "_LoadoutPresenter__onChangeSetupIndex", 
    "_LoadoutPresenter__onDoLeaveAction", 
    "_LoadoutPresenter__onItemUpdated", 
    "_LoadoutPresenter__onKickedFromPrebattle", 
    "_LoadoutPresenter__onMembersUpdate", 
    "_LoadoutPresenter__onPanelSlotSelect", 
    "_LoadoutPresenter__onPrebattleLeft", 
    "_LoadoutPresenter__onRevert", 
    "_LoadoutPresenter__onSpecializationSelect", 
    "_LoadoutPresenter__onVehicleChanged", 
    "_LoadoutPresenter__platoonCtrl", 
    "_LoadoutPresenter__setCurrentSection", 
    "_LoadoutPresenter__updateModel", 
    "_STATES_OBSERVER", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "_finalize", 
    "_getBackportTooltipData", 
    "_getChildComponents", 
    "_getEquipmentsPairs", 
    "_getEvents", 
    "_getGroupController", 
    "_getListeners", 
    "_onLoading", 
    "_recreateVehicleSetups", 
    "_updateAmmunitionGroupsController", 
    "createToolTip", 
    "getSlotSelectionObserver", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__createVehicleCopy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__createVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__doChangeSetupIndex

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__isAmmunitionPanelDisabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__isNewSetupLayoutIndexValid

- Kind: method
- Signature: (self, hudGroupID, newLayoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onAcceptComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onChangeSetupIndex

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onDoLeaveAction

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onItemUpdated

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onKickedFromPrebattle

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onPanelSlotSelect

- Kind: method
- Signature: (self, groupId, sectionName, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onPrebattleLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onRevert

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onSpecializationSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__setCurrentSection

- Kind: method
- Signature: (self, selectedSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._getBackportTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._getEquipmentsPairs

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._getGroupController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._recreateVehicleSetups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._updateAmmunitionGroupsController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter.getSlotSelectionObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ShellsPresenter__createShellItem", 
    "_ShellsPresenter__exchangeRates", 
    "_ShellsPresenter__fillShellItemPriceModel", 
    "_ShellsPresenter__itemsCache", 
    "_ShellsPresenter__onShellUpdate", 
    "_ShellsPresenter__updateShellItem", 
    "_ShellsPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getDealPanel", 
    "_getEvents", 
    "_onSlotAction", 
    "_onSwapSlots", 
    "_setHasChanges", 
    "_updateModel", 
    "isShellState"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._ShellsPresenter__createShellItem

- Kind: method
- Signature: (self, shell, installedShell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._ShellsPresenter__fillShellItemPriceModel

- Kind: method
- Signature: (self, shellItemPrice, itemPriceModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._ShellsPresenter__onShellUpdate

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._ShellsPresenter__updateShellItem

- Kind: method
- Signature: (self, shellModels, shellModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._getDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._onSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._onSwapSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._setHasChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter.isShellState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 419, 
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

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._FrontlineLoadoutStatesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_stateID"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter._LoadoutStatesObserver"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._FrontlineLoadoutStatesObserver._stateID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._FrontlineLoadoutStatesObserver"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_LoadoutStatesObserver__loadoutController", 
    "_stateID", 
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onStateChanged"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver._stateID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver"
}

### frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.getLobbyStateMachine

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

- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter._ConsumablesPresenter__onAdd (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter._createProvider (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter._getCallbacks (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter._onRevertItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter._updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter.createSlotActions (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ConsumablesPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onDeconstructed (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onDemountItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onGetMoreCurrency (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onUpgradeItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._createProvider (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._getCallbacks (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._onRevertItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter._updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter.createSlotActions (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.EquipmentsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FLHangarAmmunitionGroupsController — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FLHangarAmmunitionGroupsController._getGroups (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FLHangarAmmunitionGroupsController — INHERITS → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__applyAbilitiesToTypeSettings (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__fillDetailsSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__getCurrentLayoutItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onApplyToTypeChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onBattleAbilitiesUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onChangedVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onCurrentAbilityLevelChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onDealCancelled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onEpicUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__onGameModeStatusChange (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__updateDetails (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._FrontlineAbilityPresenter__updateProvider (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._createProvider (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._getKeySettings (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._getSlotIdxByCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._onAdd (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._onRevertItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._onSlotSelected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._revertItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._selectItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._update (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter.createSlotActions (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter.updateBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter._vehicle (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineAbilityPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineConst — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineConst._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineConst — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineLoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineLoadoutPresenter._createAmmunitionGroupsController (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineLoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineLoadoutPresenter._getChildComponents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineLoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineLoadoutPresenter.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineLoadoutPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineShellsPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineShellsPresenter.isShellState (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.FrontlineShellsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.attachCursor (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.changeSpace (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.createBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.createLobby (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.destroyBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.destroyLobby (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.detachCursor (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.getApp (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.getAppStateID (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.getDefBattleApp (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.getSpaceID (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.getWaitingWorker (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.handleKey (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.init (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.showLobby (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.switchAccountEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader.syncCursor (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter._InstructionsPresenter__onAdd (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter._createProvider (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter._getCallbacks (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter._onRevertItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter._updateInteractor (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter._updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter.createSlotActions (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.InstructionsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__canChangeVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__createVehicleCopy (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__createVehicleItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__doChangeSetupIndex (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__getVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__isAmmunitionPanelDisabled (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__isNewSetupLayoutIndexValid (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onAcceptComplete (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onCacheResync (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onChangeSetupIndex (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onDoLeaveAction (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onItemUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onKickedFromPrebattle (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onMembersUpdate (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onPanelSlotSelect (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onPrebattleLeft (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onRevert (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onSpecializationSelect (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onVehicleChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__setCurrentSection (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._LoadoutPresenter__updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._createAmmunitionGroupsController (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._getBackportTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._getChildComponents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._getEquipmentsPairs (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._getListeners (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._recreateVehicleSetups (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._updateAmmunitionGroupsController (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter.getSlotSelectionObserver (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter._getGroupController (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter.prbDispatcher (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.LoadoutPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._ShellsPresenter__createShellItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._ShellsPresenter__fillShellItemPriceModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._ShellsPresenter__onShellUpdate (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._ShellsPresenter__updateShellItem (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._createProvider (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._getDealPanel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._onSlotAction (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._onSwapSlots (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._setHasChanges (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter._updateModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter.isShellState (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.ShellsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._FrontlineLoadoutStatesObserver — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._FrontlineLoadoutStatesObserver._stateID (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._FrontlineLoadoutStatesObserver — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter._LoadoutStatesObserver (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver.isObservingState (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver.onEnterState (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver.onStateChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver._stateID (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter._LoadoutStatesObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.presenters.frontline_loadout_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:47Z | runtime_introspection | Read-only REPL inventory: 148 symbols and 148 relationships.
