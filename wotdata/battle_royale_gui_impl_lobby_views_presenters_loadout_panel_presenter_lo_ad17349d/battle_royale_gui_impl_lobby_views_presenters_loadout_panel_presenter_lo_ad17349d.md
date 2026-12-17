# battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter runtime API

- Module: battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:54Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BattleRoyaleLoadoutPresenter", 
    "CommanderPresenter", 
    "LoadoutContainerPresenter", 
    "R", 
    "TViewModel", 
    "ViewComponent", 
    "absolute_import", 
    "g_currentVehicle", 
    "isIncorrectVehicle"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_BattleRoyaleLoadoutPresenter__battleRoyaleController", 
    "_BattleRoyaleLoadoutPresenter__setEquipmentAndAbilities", 
    "_BattleRoyaleLoadoutPresenter__setRespawnAbility", 
    "_BattleRoyaleLoadoutPresenter__setShells", 
    "_BattleRoyaleLoadoutPresenter__showUpgrades", 
    "_BattleRoyaleLoadoutPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "getTooltipData", 
    "update"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__setEquipmentAndAbilities

- Kind: method
- Signature: (self, vehicle, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/battle_royale_loadout_presenter.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__setRespawnAbility

- Kind: method
- Signature: (respawn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "respawn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/battle_royale_loadout_presenter.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__setShells

- Kind: method
- Signature: (self, vehicle, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/battle_royale_loadout_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__showUpgrades

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/battle_royale_loadout_presenter.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__updateModel

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/battle_royale_loadout_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/battle_royale_loadout_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/battle_royale_loadout_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/battle_royale_loadout_presenter.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter.getTooltipData

- Kind: method
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/battle_royale_loadout_presenter.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter.update

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/battle_royale_loadout_presenter.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_CommanderPresenter__appLoader", 
    "_CommanderPresenter__battleRoyaleController", 
    "_CommanderPresenter__getCommanderID", 
    "_CommanderPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTip", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter._CommanderPresenter__getCommanderID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/commander_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter._CommanderPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/commander_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/commander_presenter.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/commander_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/commander_presenter.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter.update

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/commander_presenter.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BATTLE_ROYALE_LOADOUT", 
    "_CHILDREN", 
    "_LoadoutContainerPresenter__onCurrentVehicleChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addChild", 
    "_getEvents", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter._LoadoutContainerPresenter__onCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/loadout_panel_presenter.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter._addChild

- Kind: method
- Signature: (self, posId, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/loadout_panel_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/loadout_panel_presenter.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/loadout_panel_presenter/loadout_panel_presenter.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent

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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent", 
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

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.isIncorrectVehicle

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/battle_royale/br_helpers.py", 
    "first_line": 90, 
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

- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__setEquipmentAndAbilities (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__setRespawnAbility (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__setShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__showUpgrades (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._BattleRoyaleLoadoutPresenter__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter.getTooltipData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.BattleRoyaleLoadoutPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter._CommanderPresenter__getCommanderID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter._CommanderPresenter__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.CommanderPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter._LoadoutContainerPresenter__onCurrentVehicleChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter._addChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.LoadoutContainerPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.loadout_panel_presenter.loadout_panel_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:54Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 48 relationships.
