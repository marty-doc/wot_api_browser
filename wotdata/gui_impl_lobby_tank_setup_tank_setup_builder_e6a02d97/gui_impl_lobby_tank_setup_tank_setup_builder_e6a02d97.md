# gui.impl.lobby.tank_setup.tank_setup_builder runtime API

- Module: gui.impl.lobby.tank_setup.tank_setup_builder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:51Z
- Symbols: 125
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.tank_setup_builder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BattleBoosterInteractor", 
    "BattleBoosterSetupSubView", 
    "ConsumableInteractor", 
    "ConsumableSetupSubView", 
    "HangarTankSetupBuilder", 
    "MainTankSetupModel", 
    "OptDeviceInteractor", 
    "OptDeviceSetupSubView", 
    "ShellInteractor", 
    "ShellSetupSubView", 
    "TankSetupBuilder", 
    "TankSetupComponent", 
    "namedtuple"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createAutoRenewal", 
    "applyQuit", 
    "buyMore", 
    "confirm", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.applyQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.buyMore

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "onlyInstalled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BattleBoosterSetupSubView__onAdd", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_createTabsController", 
    "revertItem", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView._BattleBoosterSetupSubView__onAdd

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/battle_booster_setup.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/battle_booster_setup.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView._createTabsController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/battle_booster_setup.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView.revertItem

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/battle_booster_setup.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView.updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotID", 
      "fullUpdate", 
      "updateData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/battle_booster_setup.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ConsumableInteractor__installedIndices", 
    "_createAutoRenewal", 
    "applyQuit", 
    "buyMore", 
    "confirm", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/consumable.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.applyQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.buyMore

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/consumable.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/consumable.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/consumable.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "onlyInstalled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/consumable.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ConsumableSetupSubView__onAdd", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_createTabsController", 
    "revertItem"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView._ConsumableSetupSubView__onAdd

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/consumable_setup.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/consumable_setup.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView._createTabsController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/consumable_setup.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView.revertItem

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/consumable_setup.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.HangarTankSetupBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "configureComponents"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_builder.HangarTankSetupBuilder.configureComponents

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.HangarTankSetupBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_builder.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "battleBoostersSetup", 
    "consumablesSetup", 
    "getBattleBoostersSetupType", 
    "getConsumablesSetupType", 
    "getOptDevicesSetupType", 
    "getSelectedSetup", 
    "getShellsSetupType", 
    "optDevicesSetup", 
    "setSelectedSetup", 
    "shellsSetup"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/main_tank_setup_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.battleBoostersSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.consumablesSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getBattleBoostersSetupType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/main_tank_setup_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getConsumablesSetupType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/main_tank_setup_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getOptDevicesSetupType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/main_tank_setup_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getSelectedSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/main_tank_setup_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getShellsSetupType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/main_tank_setup_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.optDevicesSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.setSelectedSetup

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/main_tank_setup_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.shellsSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_OptDeviceInteractor__canInstall", 
    "changeSlotItem", 
    "confirm", 
    "deconstructProcess", 
    "demountItem", 
    "demountProcess", 
    "getVehicleAfterInstall", 
    "revert", 
    "setItemInCurrentLayout", 
    "showExitConfirmDialog", 
    "swapSlots", 
    "updateAmmunitionPanelChangedItems", 
    "updateFrom", 
    "upgradeModule"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor._OptDeviceInteractor__canInstall

- Kind: method
- Signature: (self, item, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/opt_device.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.changeSlotItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.deconstructProcess

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.demountItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.demountProcess

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/opt_device.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/opt_device.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.setItemInCurrentLayout

- Kind: method
- Signature: (self, slotID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotID", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/opt_device.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.showExitConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.swapSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID", 
      "actionType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "swap"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/opt_device.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.updateAmmunitionPanelChangedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/opt_device.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "onlyInstalled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/opt_device.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.upgradeModule

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_OptDeviceSetupSubView__onDemountItem", 
    "_OptDeviceSetupSubView__onUpgradeItem", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_createFilter", 
    "_createTabsController", 
    "_introductionUpdate", 
    "_onDeconstructed", 
    "_onGetMoreCurrency", 
    "_onIntroPassed", 
    "_removeListeners", 
    "_selectItem", 
    "_setTab", 
    "_updateItemByFilter", 
    "_updateSlots", 
    "_updateTabs", 
    "revertItem", 
    "update", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._OptDeviceSetupSubView__onDemountItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._OptDeviceSetupSubView__onUpgradeItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._createFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._createTabsController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._introductionUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabName", 
      "forceUpdateTabs"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._onDeconstructed

- Kind: method
- Signature: (self, deconstructedItemsOnVehicle, upgradItemPair)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deconstructedItemsOnVehicle", 
      "upgradItemPair"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._onGetMoreCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._onIntroPassed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._selectItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._setTab

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._updateItemByFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fullUpdate", 
      "updateData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._updateTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView.revertItem

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView.updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotID", 
      "fullUpdate", 
      "updateData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_createAutoRenewal", 
    "_playerLayout", 
    "_resetPlayerLayout", 
    "affectsTTC", 
    "applyQuit", 
    "changeShell", 
    "changeSlotsOrderByIntCD", 
    "confirm", 
    "getChangedList", 
    "getCurrentLayout", 
    "getCurrentShellSlotID", 
    "getInstalledLayout", 
    "getName", 
    "getPlayerLayout", 
    "getSetupLayout", 
    "getVehicleAfterInstall", 
    "hasChanged", 
    "isPlayerLayout", 
    "revert", 
    "setItem", 
    "showExitConfirmDialog", 
    "swapSlots", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor._resetPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.affectsTTC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.applyQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.changeShell

- Kind: method
- Signature: (self, intCD, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.changeSlotsOrderByIntCD

- Kind: method
- Signature: (self, newShellIntCDsOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newShellIntCDsOrder"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getChangedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getCurrentShellSlotID

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.hasChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.isPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.setItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.showExitConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.swapSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID", 
      "actionType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "swap"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "onlyInstalled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/shell.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ShellSetupSubView__onItemsSyncCompleted", 
    "_ShellSetupSubView__onShellUpdate", 
    "_ShellSetupSubView__onShowItemInfo", 
    "_ShellSetupSubView__onSwapSlots", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_createTabsController", 
    "_getDealPanel", 
    "_removeListeners", 
    "_updateSlots", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onItemsSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/shell_setup.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onShellUpdate

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/shell_setup.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onShowItemInfo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/shell_setup.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onSwapSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionType", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/shell_setup.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/shell_setup.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._createTabsController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/shell_setup.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._getDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/shell_setup.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/shell_setup.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fullUpdate", 
      "updateData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/shell_setup.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView.updateSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotID", 
      "fullUpdate", 
      "updateData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/sub_views/shell_setup.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_TankSetupBuilder__viewModelClazz", 
    "_vehItem", 
    "addComponent", 
    "build", 
    "clear", 
    "configureBuild", 
    "configureComponents", 
    "getViewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.addComponent

- Kind: method
- Signature: (components, subModel, subView, interactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "components", 
      "subModel", 
      "subView", 
      "interactor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_builder.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.build

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "components"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_builder.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_builder.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.configureBuild

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_builder.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.configureComponents

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_builder.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_builder.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_TankSetupComponent(subModel, subViewClazz, interactor)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "interactor", 
    "subModel", 
    "subViewClazz"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent", 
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

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _TankSetupComponent object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent", 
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

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _TankSetupComponent object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent", 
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

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent.interactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent.subModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent.subViewClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent"
}

### gui.impl.lobby.tank_setup.tank_setup_builder.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView._BattleBoosterSetupSubView__onAdd (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView.revertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.BattleBoosterSetupSubView — INHERITS → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView._ConsumableSetupSubView__onAdd (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView.revertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ConsumableSetupSubView — INHERITS → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.HangarTankSetupBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.HangarTankSetupBuilder.configureComponents (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.HangarTankSetupBuilder — INHERITS → gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getBattleBoostersSetupType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getConsumablesSetupType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getOptDevicesSetupType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.getShellsSetupType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.setSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.battleBoostersSetup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.consumablesSetup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.optDevicesSetup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel.shellsSetup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.MainTankSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor._OptDeviceInteractor__canInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.deconstructProcess (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.demountItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.demountProcess (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.setItemInCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.updateAmmunitionPanelChangedItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor.upgradeModule (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._OptDeviceSetupSubView__onDemountItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._OptDeviceSetupSubView__onUpgradeItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._createFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._introductionUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._onDeconstructed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._onGetMoreCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._onIntroPassed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._selectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._setTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._updateItemByFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView._updateTabs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView.revertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.OptDeviceSetupSubView — INHERITS → gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor._resetPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.changeShell (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.changeSlotsOrderByIntCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getChangedList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getCurrentShellSlotID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.hasChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.isPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onItemsSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onShellUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._ShellSetupSubView__onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView._updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.ShellSetupSubView — INHERITS → gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.addComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.build (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.configureBuild (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.configureComponents (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder.getViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent._asdict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent._make (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent._replace (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent.interactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent.subModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent.subViewClazz (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_builder.TankSetupComponent — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:51Z | runtime_introspection | Read-only REPL inventory: 125 symbols and 123 relationships.
