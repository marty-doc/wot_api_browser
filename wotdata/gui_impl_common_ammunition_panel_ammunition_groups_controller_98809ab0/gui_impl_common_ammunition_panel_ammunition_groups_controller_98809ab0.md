# gui.impl.common.ammunition_panel.ammunition_groups_controller runtime API

- Module: gui.impl.common.ammunition_panel.ammunition_groups_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:34Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.impl.common.ammunition_panel.ammunition_groups_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AmmunitionBlocksController", 
    "AmmunitionGroupsController", 
    "AmmunitionItemsGroup", 
    "AmmunitionPanelConstants", 
    "GROUPS_MAP", 
    "GroupData", 
    "RANDOM_GROUPS", 
    "SWITCHABLE_SECTIONS", 
    "SetupStates", 
    "TankSetupConstants", 
    "TankSetupGroupsId", 
    "absolute_import", 
    "namedtuple"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController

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

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._createViewModel

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateBattleAbilities

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateBattleBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateConsumables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateOptDevices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_autoCreating", 
    "_controller", 
    "_createAmmunitionBlockController", 
    "_createViewModel", 
    "_getGroups", 
    "_isPrebattleSwitchDisabled", 
    "_isSwitchEnabled", 
    "_setupStates", 
    "_updateGroupModel", 
    "_vehicle", 
    "createGroupsModels", 
    "finalize", 
    "getCurrentSection", 
    "getGroupIdBySection", 
    "getSectionsByGroup", 
    "updateCurrentSection", 
    "updateGroupModel", 
    "updateGroupSectionModel", 
    "updateGroupsModels", 
    "updateVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._createViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._isPrebattleSwitchDisabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._isSwitchEnabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._setupStates

- Kind: method
- Signature: (self, setupSelectorModel, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._updateGroupModel

- Kind: method
- Signature: (self, viewModel, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.createGroupsModels

- Kind: method
- Signature: (self, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.getCurrentSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.getGroupIdBySection

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.getSectionsByGroup

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateCurrentSection

- Kind: method
- Signature: (self, currentSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateGroupModel

- Kind: method
- Signature: (self, groupID, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateGroupSectionModel

- Kind: method
- Signature: (self, sectionName, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateGroupsModels

- Kind: method
- Signature: (self, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getCurrentIndex", 
    "getGroupId", 
    "getSections", 
    "getSectionsType", 
    "getSetupSelectorType", 
    "getTotalCount", 
    "setCurrentIndex", 
    "setGroupId", 
    "setSections", 
    "setTotalCount", 
    "setupSelector"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getCurrentIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getGroupId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getSections

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getSectionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getSetupSelectorType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setCurrentIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setGroupId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setSections

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setTotalCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setupSelector

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionPanelConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "NO_GROUP", 
    "OPTIONAL_DEVICES_AND_BOOSTERS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionPanelConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionPanelConstants"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GroupData(groupID, sections)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "groupID", 
    "sections"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GroupData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GroupData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData.groupID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData.sections

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.SetupStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "NORMAL", 
    "WARNING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupConstants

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

### gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupConstants"
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupGroupsId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "OPTIONAL_DEVICES_AND_BOOSTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.common.ammunition_panel.ammunition_groups_controller.namedtuple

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

- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._createViewModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateBattleAbilities (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateBattleBoosters (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateConsumables (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateOptDevices (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._createViewModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._setupStates (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController._updateGroupModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.createGroupsModels (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.finalize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.getCurrentSection (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.getGroupIdBySection (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.getSectionsByGroup (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateCurrentSection (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateGroupModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateGroupSectionModel (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateGroupsModels (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController.updateVehicle (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getCurrentIndex (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getGroupId (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getSections (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getSectionsType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getSetupSelectorType (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.getTotalCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setCurrentIndex (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setGroupId (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setSections (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setTotalCount (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup — DECLARES_PROPERTY → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup.setupSelector (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionItemsGroup — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionPanelConstants — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionPanelConstants._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionPanelConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData._asdict (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData._make (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData._replace (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData — DECLARES_PROPERTY → gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData.groupID (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData — DECLARES_PROPERTY → gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData.sections (Runtime property descriptor)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.GroupData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.SetupStates — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupConstants — DECLARES_METHOD → gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.ammunition_groups_controller.TankSetupGroupsId — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:35Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 50 relationships.
