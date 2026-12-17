# comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter runtime API

- Module: comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:11Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Comp7LightLoadoutPresenter", 
    "Comp7LightShellsPresenter", 
    "ConsumablesPresenter", 
    "EquipmentsPresenter", 
    "InstructionsPresenter", 
    "LoadoutPresenter", 
    "R", 
    "ShellsPresenter", 
    "_Comp7LightLoadoutStatesObserver", 
    "_LoadoutStatesObserver", 
    "absolute_import", 
    "getLobbyStateMachine", 
    "typing"
  ]
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter"
  ]
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/hangar/presenters/comp7_light_loadout_presenter.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightShellsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightShellsPresenter.isShellState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightShellsPresenter"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._ConsumablesPresenter__onAdd

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/consumables_presenter.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInteractingItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/consumables_presenter.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/consumables_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/consumables_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/consumables_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recreate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/consumables_presenter.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/consumables_presenter.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onDeconstructed

- Kind: method
- Signature: (self, deconstructedItemsOnVehicle, upgradItemPair)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deconstructedItemsOnVehicle", 
      "upgradItemPair"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/equipments_presenter.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onDemountItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter", 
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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onGetMoreCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/equipments_presenter.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onUpgradeItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter", 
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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onWotPlusStatusChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/equipments_presenter.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInteractingItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/equipments_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/equipments_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/equipments_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/equipments_presenter.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recreate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/equipments_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/equipments_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/equipments_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._InstructionsPresenter__onAdd

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/instructions_presenter.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInteractingItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/instructions_presenter.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/instructions_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/instructions_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/instructions_presenter.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._updateInteractor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/instructions_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recreate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/instructions_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/instructions_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__createVehicleCopy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__createVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__doChangeSetupIndex

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__isAmmunitionPanelDisabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__isNewSetupLayoutIndexValid

- Kind: method
- Signature: (self, hudGroupID, newLayoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hudGroupID", 
      "newLayoutIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onAcceptComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onChangeSetupIndex

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onDoLeaveAction

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onItemUpdated

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onKickedFromPrebattle

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onPanelSlotSelect

- Kind: method
- Signature: (self, groupId, sectionName, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "groupId", 
      "sectionName", 
      "slotIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onPrebattleLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onRevert

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onSpecializationSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__setCurrentSection

- Kind: method
- Signature: (self, selectedSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recreate", 
      "sectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getBackportTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getEquipmentsPairs

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getGroupController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._recreateVehicleSetups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._updateAmmunitionGroupsController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recreate", 
      "sectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter.getSlotSelectionObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__createShellItem

- Kind: method
- Signature: (self, shell, installedShell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shell", 
      "installedShell"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__fillShellItemPriceModel

- Kind: method
- Signature: (self, shellItemPrice, itemPriceModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shellItemPrice", 
      "itemPriceModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__onShellUpdate

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__updateShellItem

- Kind: method
- Signature: (self, shellModels, shellModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shellModels", 
      "shellModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInteractingItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._getDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._onSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._onSwapSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._setHasChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "autoloadEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recreate"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter.isShellState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._Comp7LightLoadoutStatesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_stateID"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter._LoadoutStatesObserver"
  ]
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._Comp7LightLoadoutStatesObserver._stateID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._Comp7LightLoadoutStatesObserver"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver._stateID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.getLobbyStateMachine

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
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

- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightShellsPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightShellsPresenter.isShellState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightShellsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._ConsumablesPresenter__onAdd (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._createProvider (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._onRevertItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter.createSlotActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onDeconstructed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onDemountItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onGetMoreCurrency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onUpgradeItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._createProvider (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._onRevertItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter.createSlotActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._InstructionsPresenter__onAdd (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._createProvider (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._onRevertItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._updateInteractor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter.createSlotActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__canChangeVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__createVehicleCopy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__createVehicleItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__doChangeSetupIndex (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__getVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__isAmmunitionPanelDisabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__isNewSetupLayoutIndexValid (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onAcceptComplete (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onCacheResync (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onChangeSetupIndex (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onDoLeaveAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onItemUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onKickedFromPrebattle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onMembersUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onPanelSlotSelect (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onPrebattleLeft (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onRevert (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onSpecializationSelect (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onVehicleChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__setCurrentSection (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._createAmmunitionGroupsController (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getBackportTooltipData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getEquipmentsPairs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._recreateVehicleSetups (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._updateAmmunitionGroupsController (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter.getSlotSelectionObserver (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getGroupController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter.prbDispatcher (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__createShellItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__fillShellItemPriceModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__onShellUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__updateShellItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._createProvider (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._getDealPanel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._onSlotAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._onSwapSlots (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._setHasChanges (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter.isShellState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._Comp7LightLoadoutStatesObserver — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._Comp7LightLoadoutStatesObserver._stateID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._Comp7LightLoadoutStatesObserver — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter._LoadoutStatesObserver (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.isObservingState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.onEnterState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.onStateChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver._stateID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:11Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 92 relationships.
