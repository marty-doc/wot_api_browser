# gui.impl.battle.battle_page.ammunition_panel.groups_controller runtime API

- Module: gui.impl.battle.battle_page.ammunition_panel.groups_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:01Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### gui.impl.battle.battle_page.ammunition_panel.groups_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AmmunitionGroupsController", 
    "AmmunitionPanelConstants", 
    "COMMAND_MAPPING", 
    "CommandMapping", 
    "IBattleSessionProvider", 
    "PrebattleAmmunitionBlocksController", 
    "PrebattleAmmunitionGroupsController", 
    "PrebattleAmmunitionItemsGroup", 
    "RANDOM_GROUPS", 
    "RespawnAmmunitionBlocksController", 
    "RespawnAmmunitionGroupsController", 
    "_GROUPS_COMMANDS", 
    "absolute_import", 
    "dependency", 
    "getHotKeyList"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController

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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._createViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._isPrebattleSwitchDisabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._isSwitchEnabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._setupStates

- Kind: method
- Signature: (self, setupSelectorModel, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._updateGroupModel

- Kind: method
- Signature: (self, viewModel, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.createGroupsModels

- Kind: method
- Signature: (self, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getCurrentSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getGroupIdBySection

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getSectionsByGroup

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateCurrentSection

- Kind: method
- Signature: (self, currentSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupModel

- Kind: method
- Signature: (self, groupID, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupSectionModel

- Kind: method
- Signature: (self, sectionName, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupsModels

- Kind: method
- Signature: (self, groupsArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants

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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PrebattleAmmunitionBlocksController__currentShellIntCD", 
    "_PrebattleAmmunitionBlocksController__nextShellIntCD", 
    "_PrebattleAmmunitionBlocksController__settingsCore", 
    "_updateShells", 
    "onCurrentShellChanged", 
    "onNextShellChanged"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController.onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/blocks_controller.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController.onNextShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/blocks_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController", 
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
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/groups_controller.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._createViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/groups_controller.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/groups_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._isSwitchEnabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/groups_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._setupStates

- Kind: method
- Signature: (self, setupSelectorModel, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "setupSelectorModel", 
      "groupSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/groups_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController.onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/groups_controller.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController.onNextShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/groups_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getSetupSelectorType", 
    "setupSelector"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.ammunition_items_group.AmmunitionItemsGroup"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/prebattle_ammunition_items_group.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup.getSetupSelectorType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/prebattle_ammunition_items_group.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup.setupSelector

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup"
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_updateConsumables", 
    "_updateShells"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController._updateConsumables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController._updateShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController", 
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

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_RespawnAmmunitionGroupsController__sessionProvider", 
    "_createAmmunitionBlockController", 
    "_getGroups", 
    "_isPrebattleSwitchDisabled"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController", 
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
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/groups_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/groups_controller.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._isPrebattleSwitchDisabled

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_page/ammunition_panel/groups_controller.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_page.ammunition_panel.groups_controller.getHotKeyList

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/keybord_helpers.py", 
    "first_line": 20, 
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

- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._createViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._setupStates (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController._updateGroupModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.createGroupsModels (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.finalize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getCurrentSection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getGroupIdBySection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.getSectionsByGroup (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateCurrentSection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupSectionModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateGroupsModels (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController.updateVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionGroupsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.AmmunitionPanelConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController.onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController.onNextShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._createViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController._setupStates (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController.onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController.onNextShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionGroupsController — INHERITS → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup.getSetupSelectorType (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup — DECLARES_PROPERTY → gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup.setupSelector (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.PrebattleAmmunitionItemsGroup — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.common.ammunition_items_group.AmmunitionItemsGroup (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController._updateConsumables (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionBlocksController — INHERITS → gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController — DECLARES_METHOD → gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController._isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController — INHERITS → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.impl.battle.battle_page.ammunition_panel.groups_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:01Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 81 relationships.
