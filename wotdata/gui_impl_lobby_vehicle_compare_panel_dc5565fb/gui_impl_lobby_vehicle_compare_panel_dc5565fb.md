# gui.impl.lobby.vehicle_compare.panel runtime API

- Module: gui.impl.lobby.vehicle_compare.panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:07Z
- Symbols: 104
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_compare.panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "AmmunitionGroupsController", 
    "AmmunitionItemsSection", 
    "AmmunitionPanelConstants", 
    "BaseAmmunitionBlocksController", 
    "BaseAmmunitionPanel", 
    "CompareAmmunitionBlocksController", 
    "CompareAmmunitionGroupsController", 
    "CompareAmmunitionPanel", 
    "CompareBattleBoostersBlock", 
    "CompareCamouflageBlock", 
    "CompareConsumablesBlock", 
    "CompareOptDeviceBlock", 
    "CompareShellsBlock", 
    "GroupData", 
    "TankSetupConstants", 
    "_COMPARE_GROUPS", 
    "tabUpdateFunc"
  ]
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController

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

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._createViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._isPrebattleSwitchDisabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._isSwitchEnabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._setupStates

- Kind: method
- Signature: (self, setupSelectorModel, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._updateGroupModel

- Kind: method
- Signature: (self, viewModel, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.createGroupsModels

- Kind: method
- Signature: (self, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.getCurrentSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.getGroupIdBySection

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.getSectionsByGroup

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateCurrentSection

- Kind: method
- Signature: (self, currentSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateGroupModel

- Kind: method
- Signature: (self, groupID, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateGroupSectionModel

- Kind: method
- Signature: (self, sectionName, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateGroupsModels

- Kind: method
- Signature: (self, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getName", 
    "getNewItemsCount", 
    "getSlots", 
    "getSlotsType", 
    "getType", 
    "getVehicle", 
    "getVehicleType", 
    "setName", 
    "setNewItemsCount", 
    "setSlots", 
    "setType", 
    "setVehicle", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getNewItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setNewItemsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection"
}

### gui.impl.lobby.vehicle_compare.panel.AmmunitionPanelConstants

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

### gui.impl.lobby.vehicle_compare.panel.AmmunitionPanelConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.AmmunitionPanelConstants"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ctx", 
    "_currentSection", 
    "_getTabs", 
    "_sections", 
    "_vehicle", 
    "addSections", 
    "getCurrentSection", 
    "getSectionsByGroup", 
    "updateCurrentSection", 
    "updateVehicle"
  ], 
  "bases": [
    "gui.impl.common.tabs_controller.TabsController"
  ]
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController._getTabs

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.addSections

- Kind: method
- Signature: (self, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.getCurrentSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.getSectionsByGroup

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.updateCurrentSection

- Kind: method
- Signature: (self, currentSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel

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

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel._updateSwitchingProgress

- Kind: method
- Signature: (self, isInProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.changeSelectedSection

- Kind: method
- Signature: (self, selectedSection, selectedSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.getGroupIdBySection

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.getSectionsByGroup

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.isNewSetupLayoutIndexValid

- Kind: method
- Signature: (self, hudGroupID, newLayoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.updateSection

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.updateSectionsWithKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

### gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel"
}

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_createViewModel", 
    "_updateBattleBoosters", 
    "_updateCamouflage", 
    "_updateConsumables", 
    "_updateOptDevices", 
    "_updateShells"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController"
  ]
}

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._createViewModel

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController"
}

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateBattleBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController"
}

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateCamouflage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController"
}

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateConsumables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController"
}

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateOptDevices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController"
}

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController"
}

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createAmmunitionBlockController", 
    "_getGroups"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController"
}

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
  ]
}

### gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionPanel._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionPanel"
}

### gui.impl.lobby.vehicle_compare.panel.CompareBattleBoostersBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_updateSlotWithItem"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock"
  ]
}

### gui.impl.lobby.vehicle_compare.panel.CompareBattleBoostersBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareBattleBoostersBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_createSlots", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "createBlock", 
    "updateBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._createSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock.updateBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getKeySettings", 
    "_updateSlotWithItem"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock"
  ]
}

### gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_updateSlotWithItem", 
    "_updateSpecializations"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock"
  ]
}

### gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock._updateSpecializations

- Kind: method
- Signature: (self, slotModel, slotItem, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_CompareShellsBlock__itemsCache", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateSlotWithItem", 
    "createBlock", 
    "updateBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

### gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock.updateBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock"
}

### gui.impl.lobby.vehicle_compare.panel.GroupData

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

### gui.impl.lobby.vehicle_compare.panel.GroupData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.GroupData"
}

### gui.impl.lobby.vehicle_compare.panel.GroupData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GroupData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.GroupData"
}

### gui.impl.lobby.vehicle_compare.panel.GroupData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GroupData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.GroupData"
}

### gui.impl.lobby.vehicle_compare.panel.GroupData.groupID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.GroupData"
}

### gui.impl.lobby.vehicle_compare.panel.GroupData.sections

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.GroupData"
}

### gui.impl.lobby.vehicle_compare.panel.TankSetupConstants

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

### gui.impl.lobby.vehicle_compare.panel.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_compare.panel.TankSetupConstants"
}

### gui.impl.lobby.vehicle_compare.panel.tabUpdateFunc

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

- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._setupStates (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController._updateGroupModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.createGroupsModels (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.getCurrentSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.getGroupIdBySection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.getSectionsByGroup (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateCurrentSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateGroupModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateGroupSectionModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateGroupsModels (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionGroupsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getNewItemsCount (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setNewItemsCount (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionItemsSection — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionPanelConstants — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.AmmunitionPanelConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.AmmunitionPanelConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController._getTabs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.addSections (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.getCurrentSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.getSectionsByGroup (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.updateCurrentSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionBlocksController — INHERITS → gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel._updateSwitchingProgress (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.changeSelectedSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.getGroupIdBySection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.getSectionsByGroup (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.isNewSetupLayoutIndexValid (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.updateSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.updateSectionsWithKeySettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.panel.BaseAmmunitionPanel — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateBattleBoosters (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateCamouflage (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateConsumables (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateOptDevices (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionGroupsController — INHERITS → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareAmmunitionPanel — INHERITS → gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareBattleBoostersBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareBattleBoostersBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareBattleBoostersBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BattleBoostersBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._createSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getSectionName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock.createBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock.updateBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareCamouflageBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock._getKeySettings (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareConsumablesBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock._updateSpecializations (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareOptDeviceBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.OptDeviceBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getAmmunitionSlotModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getInstalled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getSectionName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock._updateSlotWithItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock.createBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock.updateBlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.CompareShellsBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.GroupData — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.GroupData._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.GroupData — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.GroupData._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.GroupData — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.GroupData._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.GroupData — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.panel.GroupData.groupID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.panel.GroupData — DECLARES_PROPERTY → gui.impl.lobby.vehicle_compare.panel.GroupData.sections (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.panel.GroupData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.panel.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.vehicle_compare.panel.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.panel.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:07Z | runtime_introspection | Read-only REPL inventory: 104 symbols and 102 relationships.
