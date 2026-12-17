# fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller runtime API

- Module: fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:52Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AmmunitionPanelConstants", 
    "FunRandomHangarAmmunitionBlocksController", 
    "FunRandomHangarAmmunitionGroupsController", 
    "FunRandomLoadoutConstants", 
    "FunSubModesWatcher", 
    "GroupData", 
    "HangarAmmunitionGroupsController", 
    "SWITCHABLE_SECTIONS", 
    "TankSetupConstants", 
    "absolute_import", 
    "hasDesiredSubMode", 
    "typing"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.AmmunitionPanelConstants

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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.AmmunitionPanelConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.AmmunitionPanelConstants", 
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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_updateFunRandomCustomAbilities", 
    "_updateFunRandomCustomShells"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController._updateFunRandomCustomAbilities

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController", 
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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController._updateFunRandomCustomShells

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController", 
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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_FunRandomHangarAmmunitionGroupsController__getSubModeGroups", 
    "_createAmmunitionBlockController", 
    "_getGroups", 
    "_isSwitchEnabled"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._FunRandomHangarAmmunitionGroupsController__getSubModeGroups

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController", 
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
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_groups_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_groups_controller.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._isSwitchEnabled

- Kind: method
- Signature: (self, groupSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_groups_controller.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomLoadoutConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE_ABILITIES_GROUP", 
    "FUN_RANDOM_CUSTOM_ABILITIES", 
    "FUN_RANDOM_CUSTOM_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomLoadoutConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomLoadoutConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/fun_random_loadout_constants.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "subModesIDs", 
      "isOrdered"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subModesWatcher", 
      "subModeID"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData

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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData", 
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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GroupData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData", 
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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GroupData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData", 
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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData.groupID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData"
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData.sections

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData"
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createAmmunitionBlockController", 
    "_getGroups", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/groups_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/groups_controller.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController"
}

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.TankSetupConstants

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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.TankSetupConstants", 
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

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.hasDesiredSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 66, 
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

- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.AmmunitionPanelConstants — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.AmmunitionPanelConstants._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.AmmunitionPanelConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController._updateFunRandomCustomAbilities (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController._updateFunRandomCustomShells (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController — INHERITS → gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._FunRandomHangarAmmunitionGroupsController__getSubModeGroups (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._getGroups (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController — INHERITS → gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomLoadoutConstants — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomLoadoutConstants._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomLoadoutConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData._asdict (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData._make (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData._replace (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData.groupID (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData.sections (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController._getGroups (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController.prbDispatcher (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController — INHERITS → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.TankSetupConstants — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.TankSetupConstants._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:52Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 42 relationships.
