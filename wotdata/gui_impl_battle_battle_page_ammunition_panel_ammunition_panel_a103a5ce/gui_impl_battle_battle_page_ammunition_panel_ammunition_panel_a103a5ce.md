# gui.impl.battle.battle_page.ammunition_panel.ammunition_panel runtime API

- Module: gui.impl.battle.battle_page.ammunition_panel.ammunition_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:30Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseAmmunitionPanel", 
    "PrebattleAmmunitionGroupsController", 
    "PrebattleAmmunitionPanel", 
    "TankSetupConstants", 
    "absolute_import"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_controller", 
    "_createAmmunitionGroupsController", 
    "_ctx", 
    "_updateSwitchingProgress", 
    "_vehicle", 
    "changeSelectedSection", 
    "finalize", 
    "getGroupIdBySection", 
    "getSectionsByGroup", 
    "isNewSetupLayoutIndexValid", 
    "onLoading", 
    "update", 
    "updateSection", 
    "updateSectionsWithKeySettings", 
    "updateVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._updateSwitchingProgress

- Kind: method
- Signature: (self, isInProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.changeSelectedSection

- Kind: method
- Signature: (self, selectedSection, selectedSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getGroupIdBySection

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getSectionsByGroup

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.isNewSetupLayoutIndexValid

- Kind: method
- Signature: (self, hudGroupID, newLayoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSection

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSectionsWithKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_createAmmunitionBlockController", 
    "_createViewModel", 
    "_getGroups", 
    "_isSwitchEnabled", 
    "_setupStates", 
    "onCurrentShellChanged", 
    "onNextShellChanged"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._createViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._isSwitchEnabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._setupStates

- Kind: method
- Signature: (self, setupSelectorModel, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController.onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController.onNextShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "onCurrentShellChanged", 
    "onNextShellChanged"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel.onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel.onNextShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.TankSetupConstants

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

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.TankSetupConstants"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._updateSwitchingProgress (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.changeSelectedSection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.finalize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getGroupIdBySection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getSectionsByGroup (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.isNewSetupLayoutIndexValid (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.onLoading (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.update (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSectionsWithKeySettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.viewModel (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._createViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._setupStates (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController.onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController.onNextShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController — INHERITS → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel.onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel.onNextShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel — INHERITS → gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.TankSetupConstants — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:30Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 28 relationships.
