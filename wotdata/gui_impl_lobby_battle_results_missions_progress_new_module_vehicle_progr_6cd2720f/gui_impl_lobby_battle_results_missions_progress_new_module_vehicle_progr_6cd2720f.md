# gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress runtime API

- Module: gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:52Z
- Symbols: 136
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURRENCIES_CONSTANTS", 
    "GUINode", 
    "IProgressionCategoryPresenter", 
    "ModuleVehicleProgressModel", 
    "ModulesTreeViewDumper", 
    "NewModuleVehicleProgressPresenter", 
    "R", 
    "ResearchItemsData", 
    "TOOLTIPS_CONSTANTS", 
    "UnlockModuleProgressModel", 
    "UnlockVehicleProgressModel", 
    "ViewComponent", 
    "args2params", 
    "createBackportTooltipDecorator", 
    "createTooltipData", 
    "event_dispatcher", 
    "events", 
    "g_currentPreviewVehicle", 
    "getBattleResults"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.CURRENCIES_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BPBIT", 
    "BPCOIN", 
    "BPCOIN_COLOR", 
    "BPCOIN_INDEX", 
    "BRCOIN", 
    "CREDITS", 
    "CREDITS_COLOR", 
    "CREDITS_INDEX", 
    "CRYSTAL", 
    "CRYSTAL_COLOR", 
    "CRYSTAL_INDEX", 
    "EQUIP_COIN", 
    "EQUIP_COIN_COLOR", 
    "EQUIP_COIN_INDEX", 
    "ERROR", 
    "EVENT_COIN", 
    "EVENT_COIN_COLOR", 
    "EVENT_COIN_INDEX", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG_COLOR", 
    "GOLD_COLOR", 
    "GOLD_INDEX", 
    "SINGAPORE_ALTERNATIVE_CURRENCIES_SET", 
    "WDR_COIN", 
    "WDR_COIN_COLOR", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GUINode(id, state, unlockProps)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "state", 
    "unlockProps"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode", 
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

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GUINode object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode", 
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

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GUINode object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode", 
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

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode.unlockProps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getPathToResource", 
    "getViewAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/progression_presenter_interface.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/progression_presenter_interface.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getUnlockedModule", 
    "getUnlockedModuleType", 
    "getUnlockedVehicles", 
    "getUnlockedVehiclesType", 
    "onNavigate", 
    "setUnlockedModule", 
    "setUnlockedVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/module_vehicle_progress_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedModule

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/module_vehicle_progress_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedModuleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/module_vehicle_progress_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/module_vehicle_progress_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/module_vehicle_progress_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.setUnlockedModule

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/module_vehicle_progress_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.setUnlockedVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/module_vehicle_progress_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModulesTreeViewDumper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getItemData", 
    "_itemsCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModulesTreeViewDumper._getItemData

- Kind: method
- Signature: (self, node, rootItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModulesTreeViewDumper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "node", 
      "rootItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/modules_sub_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_NewModuleVehicleProgressPresenter__createUnlockModule", 
    "_NewModuleVehicleProgressPresenter__createUnlockVehicle", 
    "_NewModuleVehicleProgressPresenter__onNavigate", 
    "_NewModuleVehicleProgressPresenter__onPremiumXpBonusChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "createToolTip", 
    "finalize", 
    "getPathToResource", 
    "getTooltipData", 
    "getViewAlias", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockModule

- Kind: method
- Signature: (self, item, unlockProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "unlockProps"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockVehicle

- Kind: method
- Signature: (self, item, unlockProps, avgBattlesTillUnlock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "unlockProps", 
      "avgBattlesTillUnlock"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onNavigate

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onPremiumXpBonusChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._updateProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/new_module_vehicle_progress.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_ResearchItemsData__fixLevel", 
    "_ResearchItemsData__fixPath", 
    "_addTopNode", 
    "_canSell", 
    "_findNext2UnlockItems", 
    "_getAnnouncementData", 
    "_getNewCost", 
    "_getNodeData", 
    "_getNodesToInvalidate", 
    "_getRootUnlocksDescrs", 
    "_itemsCache", 
    "_loadAnnouncement", 
    "_loadAutoUnlockItems", 
    "_loadItems", 
    "_loadRoot", 
    "_loadTopLevel", 
    "_mayObtainForMoney", 
    "_moduleInstaller", 
    "_needLast2BuyFlag", 
    "_rootCD", 
    "_setModuleInstaller", 
    "clear", 
    "clearRootCD", 
    "getNationID", 
    "getRootCD", 
    "getRootItem", 
    "getRootNode", 
    "getTopLevel", 
    "getTopLevelByItemCD", 
    "getUrgentIds", 
    "invalidateHovered", 
    "invalidateInstalled", 
    "invalidateItem", 
    "invalidateUnlocks", 
    "invalidateVehicleCollectorState", 
    "isInstallItemsEnabled", 
    "isRedrawNodes", 
    "load", 
    "setRootCD"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._ResearchItemsData__fixLevel

- Kind: method
- Signature: (self, itemTypeID, path, maxPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "path", 
      "maxPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._ResearchItemsData__fixPath

- Kind: method
- Signature: (self, itemTypeID, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._addTopNode

- Kind: method
- Signature: (self, nodeCD, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nodeCD", 
      "node"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._canSell

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1017, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._findNext2UnlockItems

- Kind: method
- Signature: (self, nodes_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodes_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getAnnouncementData

- Kind: method
- Signature: (self, nodeCD, path, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "nodeCD", 
      "path", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getNewCost

- Kind: method
- Signature: (self, vehicleCD, level, oldCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "level", 
      "oldCost"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getNodeData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "nodeCD", 
      "rootItem", 
      "guiItem", 
      "unlockStats", 
      "unlockProps", 
      "path", 
      "level", 
      "topLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getNodesToInvalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 941, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getRootUnlocksDescrs

- Kind: method
- Signature: (self, rootItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rootItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadAnnouncement

- Kind: method
- Signature: (self, rootItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rootItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadAutoUnlockItems

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rootItem", 
      "unlockStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadItems

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rootItem", 
      "unlockStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadRoot

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rootItem", 
      "unlockStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadTopLevel

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rootItem", 
      "unlockStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._mayObtainForMoney

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._needLast2BuyFlag

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 1032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._setModuleInstaller

- Kind: method
- Signature: (cls, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "full"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.clearRootCD

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getNationID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getRootCD

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getRootItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getRootNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getTopLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getTopLevelByItemCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getUrgentIds

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateHovered

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateUnlocks

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlocks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateVehicleCollectorState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.isInstallItemsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.isRedrawNodes

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlocks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.setRootCD

- Kind: method
- Signature: (cls, cd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/data.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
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

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIconName", 
    "getItemTypeName", 
    "getLevel", 
    "getModuleId", 
    "getPriceType", 
    "getUserName", 
    "price", 
    "setIconName", 
    "setItemTypeName", 
    "setLevel", 
    "setModuleId", 
    "setUserName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_module_progress_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_module_progress_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getItemTypeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_module_progress_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_module_progress_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getModuleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_module_progress_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_module_progress_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_module_progress_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_module_progress_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setItemTypeName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_module_progress_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_module_progress_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setModuleId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_module_progress_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_module_progress_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getAvgBattlesTillUnlock", 
    "getLevel", 
    "getNationName", 
    "getPriceType", 
    "getUserName", 
    "getVehicleIcon", 
    "getVehicleId", 
    "getVehicleType", 
    "price", 
    "setAvgBattlesTillUnlock", 
    "setLevel", 
    "setNationName", 
    "setUserName", 
    "setVehicleIcon", 
    "setVehicleId", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getAvgBattlesTillUnlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getNationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getVehicleIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getVehicleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setAvgBattlesTillUnlock

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setNationName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setVehicleIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setVehicleId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/unlock_vehicle_progress_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.getBattleResults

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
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

- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.CURRENCIES_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode._asdict (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode._make (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode._replace (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode.id (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode.state (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode.unlockProps (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.GUINode — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.IProgressionCategoryPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedModule (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedModuleType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.getUnlockedVehiclesType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.setUnlockedModule (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel.setUnlockedVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModuleVehicleProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModulesTreeViewDumper — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModulesTreeViewDumper._getItemData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ModulesTreeViewDumper — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.dumpers.ResearchItemsObjDumper (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockModule (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onPremiumXpBonusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.NewModuleVehicleProgressPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._ResearchItemsData__fixLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._ResearchItemsData__fixPath (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._addTopNode (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._canSell (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._findNext2UnlockItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getAnnouncementData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getNewCost (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getNodeData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getNodesToInvalidate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._getRootUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadAnnouncement (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadAutoUnlockItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._loadTopLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._mayObtainForMoney (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._needLast2BuyFlag (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData._setModuleInstaller (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.clearRootCD (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getNationID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getRootCD (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getRootItem (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getRootNode (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getTopLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getTopLevelByItemCD (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.getUrgentIds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateHovered (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateInstalled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateItem (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateUnlocks (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.invalidateVehicleCollectorState (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.isInstallItemsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.isRedrawNodes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.load (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData.setRootCD (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ResearchItemsData — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getIconName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getItemTypeName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getModuleId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.getUserName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setIconName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setItemTypeName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setModuleId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.setUserName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel.price (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockModuleProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getAvgBattlesTillUnlock (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getNationName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getUserName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getVehicleIcon (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getVehicleId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setAvgBattlesTillUnlock (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setNationName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setUserName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setVehicleIcon (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setVehicleId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel.price (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.UnlockVehicleProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.new_module_vehicle_progress — IMPORTS → gui.shared.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:52Z | runtime_introspection | Read-only REPL inventory: 136 symbols and 134 relationships.
