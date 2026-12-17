# last_stand.gui.impl.lobby.hangar_ammunition_panel_view runtime API

- Module: last_stand.gui.impl.lobby.hangar_ammunition_panel_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:00:30Z
- Symbols: 140
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "AccountSettingsKeys", 
    "AmmoPanelSwitchPreset", 
    "AmmunitionGroupsController", 
    "AmmunitionItemsSection", 
    "AmmunitionPanelConstants", 
    "AmmunitionShellsSection", 
    "BaseAmmunitionBlocksController", 
    "BattleBoostersBlock", 
    "ConsumablesBlock", 
    "GroupData", 
    "IGuiLoader", 
    "LSAmmunitionBlocksController", 
    "LSConsumablesBlock", 
    "LSHangarAmmunitionGroupsController", 
    "LSShellsBlock", 
    "LSTankSetupConstants", 
    "LS_GROUPS", 
    "LS_GROUPS_ALTERNATIVE", 
    "OptDeviceBlock", 
    "ShellsBlock", 
    "TankSetupConstants", 
    "_CMD_KEYS_123", 
    "_CMD_KEYS_456", 
    "_PRESET_AMMO_SECTIONS", 
    "_PRESET_MAP_AMMO_KEYS", 
    "absolute_import", 
    "cycle", 
    "dependency", 
    "getLSConsumables", 
    "getSettings", 
    "setSettings", 
    "tabUpdateFunc"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AccountSettingsKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmoPanelSwitchPreset

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "PRESET_1", 
    "PRESET_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._createViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._isPrebattleSwitchDisabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._isSwitchEnabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._setupStates

- Kind: method
- Signature: (self, setupSelectorModel, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "setupSelectorModel", 
      "groupSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._updateGroupModel

- Kind: method
- Signature: (self, viewModel, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.createGroupsModels

- Kind: method
- Signature: (self, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupsArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.getCurrentSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.getGroupIdBySection

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.getSectionsByGroup

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateCurrentSection

- Kind: method
- Signature: (self, currentSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateGroupModel

- Kind: method
- Signature: (self, groupID, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupID", 
      "groupsArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateGroupSectionModel

- Kind: method
- Signature: (self, sectionName, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sectionName", 
      "groupsArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateGroupsModels

- Kind: method
- Signature: (self, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupsArray"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_groups_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getNewItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setNewItemsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_items_section.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionPanelConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionPanelConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionPanelConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_constants.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getInstalledCount", 
    "getIsWarning", 
    "getMaxCount", 
    "setInstalledCount", 
    "setIsWarning", 
    "setMaxCount"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.ammunition_items_section.AmmunitionItemsSection"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_shells_section.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.getInstalledCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_shells_section.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.getIsWarning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_shells_section.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.getMaxCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_shells_section.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.setInstalledCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_shells_section.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.setIsWarning

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_shells_section.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.setMaxCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_shells_section.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController._getTabs

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_blocks_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.addSections

- Kind: method
- Signature: (self, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "group"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_blocks_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.getCurrentSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_blocks_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.getSectionsByGroup

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_blocks_controller.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.updateCurrentSection

- Kind: method
- Signature: (self, currentSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_blocks_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_blocks_controller.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getInstalled", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateOverlayAspects", 
    "_updateSlotWithItem", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._updateOverlayAspects

- Kind: method
- Signature: (self, slotModel, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotModel", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_updateOverlayAspects", 
    "_updateSlotWithItem", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._updateOverlayAspects

- Kind: method
- Signature: (self, slotModel, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotModel", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GroupData(groupID, sections)

Attributes JSON:
{
  "attribute_count": 6, 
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

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GroupData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GroupData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData.groupID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData.sections

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader"
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createViewModel", 
    "_updateBattleBoosters", 
    "_updateLSConsumables", 
    "_updateOptDevices", 
    "_updateShells"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._createViewModel

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_ammunition_panel_view.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateBattleBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateLSConsumables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateOptDevices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "isFirst"
    ], 
    "code_flags": 16403, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getInstalled", 
    "_getKeySettings", 
    "_getLayout", 
    "_getSectionName"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_ammunition_panel_view.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_ammunition_panel_view.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_ammunition_panel_view.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_ammunition_panel_view.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createAmmunitionBlockController", 
    "_getGroups", 
    "_getPreset", 
    "_guiLoader", 
    "_setPreset", 
    "finalize", 
    "setNextPreset"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_ammunition_panel_view.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_ammunition_panel_view.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._getPreset

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_ammunition_panel_view.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._setPreset

- Kind: method
- Signature: (presetNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "presetNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_ammunition_panel_view.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_ammunition_panel_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController.setNextPreset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_ammunition_panel_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getKeySettings", 
    "_updateSlotWithItem"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_ammunition_panel_view.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/hangar_ammunition_panel_view.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSTankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "LS_CONSUMABLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getLayout", 
    "_getSectionName", 
    "_getSetupLayout", 
    "_getSlot", 
    "_updateEmptySlot", 
    "_updateOverlayAspects", 
    "_updateSlotWithItem", 
    "_updateSpecializations", 
    "createBlock"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getSlot

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateEmptySlot

- Kind: method
- Signature: (self, model, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateOverlayAspects

- Kind: method
- Signature: (self, slotModel, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotModel", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateSpecializations

- Kind: method
- Signature: (self, slotModel, slotItem, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotModel", 
      "slotItem", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ShellsBlock__isAmmoNotFull", 
    "_getAmmunitionSlotModel", 
    "_getInstalled", 
    "_getKeySettings", 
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

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._ShellsBlock__isAmmoNotFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getAmmunitionSlotModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getKeySettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getSectionName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._updateSlotWithItem

- Kind: method
- Signature: (self, model, idx, slotItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "idx", 
      "slotItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock.createBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock.updateBlock

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/ammunition_panel/ammunition_panel_blocks.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.TankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.hangar_ammunition_panel_view.TankSetupConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_constants.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.cycle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

cycle(iterable) --> cycle object

Return elements from the iterable until it is exhausted.
Then repeat the sequence indefinitely.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.getLSConsumables

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.getSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "ls26.2_keys_EU"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/ls_account_settings.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.setSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "value", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "ls26.2_keys_EU"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/ls_account_settings.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.hangar_ammunition_panel_view.tabUpdateFunc

- Kind: function
- Signature: (tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tabName"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/tabs_controller.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AccountSettingsKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmoPanelSwitchPreset — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._createViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._getGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._setupStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController._updateGroupModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.createGroupsModels (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.getCurrentSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.getGroupIdBySection (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.getSectionsByGroup (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateCurrentSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateGroupModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateGroupSectionModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateGroupsModels (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController.updateVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionGroupsController — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getName (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getNewItemsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getSlotsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.getVehicleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setName (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setNewItemsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection.setVehicleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionItemsSection — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionPanelConstants — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionPanelConstants._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionPanelConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.getInstalledCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.getIsWarning (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.getMaxCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.setInstalledCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.setIsWarning (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection.setMaxCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.AmmunitionShellsSection — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.ammunition_items_section.AmmunitionItemsSection (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController._getTabs (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.addSections (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.getCurrentSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.getSectionsByGroup (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.updateCurrentSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController.updateVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BaseAmmunitionBlocksController — INHERITS → gui.impl.common.tabs_controller.TabsController (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getInstalled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getSectionName (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._getSetupLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._updateOverlayAspects (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock._updateSlotWithItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock.createBlock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.BattleBoostersBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getInstalled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getKeySettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getSectionName (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._getSetupLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._updateOverlayAspects (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock._updateSlotWithItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock.createBlock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ConsumablesBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData._asdict (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData._make (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData._replace (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData.groupID (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData.sections (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.GroupData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.formatters (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.layoutManager (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.resourceManager (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.scale (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.systemLocale (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.tutorial (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.uiLogger (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader — DECLARES_PROPERTY → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader.windowsManager (Runtime property descriptor)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._createViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateBattleBoosters (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateLSConsumables (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateOptDevices (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController._updateShells (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSAmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getInstalled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getKeySettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock._getSectionName (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSConsumablesBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ConsumablesBlock (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._getGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._getPreset (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController._setPreset (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController.finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController.setNextPreset (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSHangarAmmunitionGroupsController — INHERITS → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock._getKeySettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock._updateSlotWithItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSShellsBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.ShellsBlock (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.LSTankSetupConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getAmmunitionSlotModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getInstalled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getSectionName (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getSetupLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._getSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateEmptySlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateOverlayAspects (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateSlotWithItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock._updateSpecializations (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock.createBlock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.OptDeviceBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._ShellsBlock__isAmmoNotFull (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getAmmunitionSlotModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getInstalled (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getKeySettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getSectionName (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._getSetupLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock._updateSlotWithItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock.createBlock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock.updateBlock (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.ShellsBlock — INHERITS → gui.impl.common.ammunition_panel.ammunition_panel_blocks.BaseBlock (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.TankSetupConstants — DECLARES_METHOD → last_stand.gui.impl.lobby.hangar_ammunition_panel_view.TankSetupConstants._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view.cycle — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.hangar_ammunition_panel_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:00:30Z | runtime_introspection | Read-only REPL inventory: 140 symbols and 136 relationships.
